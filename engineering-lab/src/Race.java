import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

public class Race {
    public static void main(String[] args) throws Exception {
        String role = args[0];
        if (!role.equals("webhook") && !role.equals("poll")) {
            try (var db = Payment.open()) {
                Runnable hook = role.equals("crash") ? () -> Runtime.getRuntime().halt(91) : () -> {};
                var event = new Payment.Capture(Long.parseLong(args[1]), args[2],
                                                Long.parseLong(args[3]), args[4]);
                int attempts = Integer.parseInt(args[5]);
                for (int i=0; i<attempts; i++) System.out.println(Payment.record(db, event, hook));
            }
            return;
        }

        // All connections must be ready before the parent releases either process.
        int count = Integer.parseInt(args[1]);
        var pool = Executors.newFixedThreadPool(count);
        var ready = new CountDownLatch(count);
        var start = new CountDownLatch(1);
        List<Future<String>> jobs = new ArrayList<>();
        try {
            for (int i=0; i<count; i++) {
                jobs.add(pool.submit(() -> {
                    try (var db = Payment.open()) {
                        ready.countDown();
                        if (!start.await(25, TimeUnit.SECONDS)) throw new TimeoutException();
                        return Payment.record(db, new Payment.Capture(1, "race", 500, "JPY"), () -> {});
                    }
                }));
            }
            if (!ready.await(15, TimeUnit.SECONDS)) throw new TimeoutException("Connections");
            Files.createFile(Path.of(role + ".ready"));
            long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(20);
            while (!Files.exists(Path.of("start"))) {
                if (System.nanoTime() > deadline) throw new TimeoutException("Barrier");
                Thread.sleep(2);
            }
            start.countDown();
            for (var job : jobs) System.out.println(job.get());
        } finally {
            pool.shutdownNow();
        }
    }
}
