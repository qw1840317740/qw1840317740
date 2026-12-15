import java.sql.*;
import java.util.Objects;

/** Input is a normalized, already authenticated provider result. */
final class Payment {
    record Capture(long order, String receipt, long amount, String currency) {}

    static Connection open() throws SQLException {
        return DriverManager.getConnection("jdbc:mysql://127.0.0.1:" + System.getenv("LAB_PORT")
            + "/lab?sslMode=DISABLED&allowPublicKeyRetrieval=true&connectTimeout=4000&socketTimeout=10000",
            "runner", Objects.requireNonNull(System.getenv("LAB_PASS")));
    }

    static int update(Connection db, String sql, Object... args) throws SQLException {
        try (var p = db.prepareStatement(sql)) {
            for (int i = 0; i < args.length; i++) p.setObject(i + 1, args[i]);
            return p.executeUpdate();
        }
    }

    static String record(Connection db, Capture c, Runnable afterInsert) throws SQLException {
        db.setAutoCommit(false);
        try {
            String result = apply(db, c, afterInsert);
            db.commit();
            return result;
        } catch (SQLException | RuntimeException ex) {
            db.rollback();
            throw ex;
        } finally {
            db.setAutoCommit(true);
        }
    }

    private static String flag(Connection db, Capture c, String reason) throws SQLException {
        update(db, "INSERT INTO review VALUES (?,?,?) ON DUPLICATE KEY UPDATE reason=reason",
               c.order(), c.receipt(), reason);
        return reason;
    }

    private static String apply(Connection db, Capture c, Runnable afterInsert) throws SQLException {
        // A row lock coordinates the webhook and reconciliation JVMs.
        String state;
        try (var p = db.prepareStatement("SELECT due,currency,state FROM orders WHERE id=? FOR UPDATE")) {
            p.setLong(1, c.order());
            try (var r = p.executeQuery()) {
                if (!r.next()) throw new SQLException("Unknown order");
                if (r.getLong(1) != c.amount() || !r.getString(2).equals(c.currency()))
                    return flag(db, c, "MISMATCH");
                state = r.getString(3);
            }
        }
        if ("cancelled".equals(state)) return flag(db, c, "CANCELLED");
        if ("paid".equals(state)) {
            try (var p = db.prepareStatement("SELECT receipt FROM ledger WHERE order_id=?")) {
                p.setLong(1, c.order());
                try (var r = p.executeQuery()) {
                    if (!r.next()) throw new SQLException("Paid order without receipt");
                    if (c.receipt().equals(r.getString(1))) return "REPLAY";
                }
            }
            return flag(db, c, "SECOND_CAPTURE");
        }
        // Receipt uniqueness also guards against reuse across orders.
        try {
            update(db, "INSERT INTO ledger VALUES (?,?,?)", c.receipt(), c.order(), c.amount());
        } catch (SQLException e) {
            if (e.getErrorCode() != 1062) throw e;
            return flag(db, c, "CONFLICT");
        }
        afterInsert.run();
        if (update(db, "UPDATE orders SET state='paid' WHERE id=? AND state='open'", c.order()) != 1)
            throw new SQLException("State transition failed");
        update(db, "INSERT INTO outbox VALUES (?, 'confirmed')", c.order());
        return "POSTED";
    }
}
