import com.sun.net.httpserver.HttpServer;
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.sql.*;
import java.util.concurrent.*;

/** Bound only to loopback. Fixed read workloads, no client-supplied SQL. */
public class Reads {
    private static final ThreadLocal<Connection> connections = ThreadLocal.withInitial(() -> {
        try { return Payment.open(); }
        catch (SQLException e) { throw new IllegalStateException(e); }
    });

    static final String CATALOG =
        "SELECT id FROM product WHERE category=? ORDER BY id DESC LIMIT 20";

    static String read(String path, int n) throws SQLException {
        String sql = switch (path) {
            case "/catalog" -> CATALOG;
            case "/search" -> "SELECT id FROM product WHERE label LIKE ? ORDER BY label LIMIT 20";
            case "/orders" -> "SELECT id FROM orders WHERE id=? AND state='open'";
            default -> throw new IllegalArgumentException();
        };
        try (var p = connections.get().prepareStatement(sql)) {
            switch (path) {
                case "/catalog" -> p.setInt(1, n % 1000);
                case "/search" -> p.setString(1, "sku-" + String.format(java.util.Locale.ROOT,"%03d",n%500) + "%");
                default -> p.setInt(1, 1000 + n % 10000);
            }
            var ids = new java.util.StringJoiner(",", "[", "]");
            try (var r = p.executeQuery()) {
                while (r.next()) ids.add(Integer.toString(r.getInt(1)));
            }
            return ids.toString();
        }
    }

    public static void main(String[] args) throws Exception {
        var http = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 64);
        http.setExecutor(Executors.newFixedThreadPool(8));
        http.createContext("/", exchange -> {
            try (exchange) {
                var uri = exchange.getRequestURI();
                int status = 200;
                String reply;
                try {
                    reply = read(uri.getPath(), Integer.parseInt(uri.getQuery()));
                } catch (Exception e) {
                    status = 500;
                    reply = "[]";
                }
                var bytes = reply.getBytes(StandardCharsets.UTF_8);
                exchange.getResponseHeaders().set("Content-Type", "application/json");
                exchange.sendResponseHeaders(status, bytes.length);
                exchange.getResponseBody().write(bytes);
            }
        });
        http.start();
        System.out.println(http.getAddress().getPort());
    }
}
