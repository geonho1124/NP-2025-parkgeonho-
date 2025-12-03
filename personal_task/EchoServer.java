import java.io.IOException;
import java.net.*;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class EchoServer {

    private final String host;
    private final int port;
    private final int backlog;
    private ServerSocket serverSocket;
    private final ExecutorService pool = Executors.newCachedThreadPool();

    public EchoServer(String host, int port, int backlog) {
        this.host = host;
        this.port = port;
        this.backlog = backlog;
    }

    public void start() throws IOException {
        InetAddress bindAddr = InetAddress.getByName(host);
        serverSocket = new ServerSocket();
        serverSocket.setReuseAddress(true);
        serverSocket.bind(new InetSocketAddress(bindAddr, port), backlog);
        System.out.printf("[+] EchoServer listening on %s:%d%n", host, port);

        try {
            while (true) {
                Socket client = serverSocket.accept();
                pool.execute(new ClientHandler(client));
            }
        } catch (IOException e) {
            System.out.println("[!] accept loop terminated: " + e.getMessage());
        } finally {
            shutdown();
        }
    }

    public void shutdown() {
        try { if (serverSocket != null && !serverSocket.isClosed()) serverSocket.close(); }
        catch (IOException ignored) {}
        pool.shutdownNow();
        System.out.println("[*] Server shutdown.");
    }

    public static void main(String[] args) {
        // 간단한 인자 파싱
        String host = (args.length >= 1) ? args[0] : "0.0.0.0";
        int port = (args.length >= 2) ? Integer.parseInt(args[1]) : 50007;

        EchoServer server = new EchoServer(host, port, 100);
        try {
            server.start();
        } catch (IOException e) {
            System.err.println("[!] Failed to start server: " + e.getMessage());
        }
    }
}
