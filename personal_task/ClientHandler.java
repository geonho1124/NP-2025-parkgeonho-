import java.io.*;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

public class ClientHandler implements Runnable {
    private static final int RECV_TIMEOUT_MS = 60_000; // 60초
    private final Socket socket;

    public ClientHandler(Socket socket) {
        this.socket = socket;
    }

    @Override
    public void run() {
        String remote = socket.getRemoteSocketAddress().toString();
        System.out.println("[+] Connected: " + remote);
        try {
            socket.setSoTimeout(RECV_TIMEOUT_MS);

            try (
                BufferedReader reader = new BufferedReader(
                    new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
                BufferedWriter writer = new BufferedWriter(
                    new OutputStreamWriter(socket.getOutputStream(), StandardCharsets.UTF_8))
            ) {
                String line;
                // 한 연결에서 여러 요청을 처리할 수 있게 루프(클라가 한 번만 보내고 종료해도 OK)
                while ((line = reader.readLine()) != null) {
                    if (line.isBlank()) continue;

                    try {
                        EchoRequest req = EchoRequest.fromJsonLine(line);
                        for (int i = 0; i < req.getN(); i++) {
                            writer.write(req.getMessage());
                            writer.write('\n');
                        }
                        writer.flush();
                    } catch (IllegalArgumentException ve) {
                        writer.write("ERROR: " + ve.getMessage());
                        writer.write('\n');
                        writer.flush();
                        // 에러 후 즉시 연결 종료
                        break;
                    }
                }
            }
        } catch (IOException e) {
            System.out.println("[!] Error handling " + remote + ": " + e.getMessage());
        } finally {
            try { socket.close(); } catch (IOException ignored) {}
            System.out.println("[-] Disconnected: " + remote);
        }
    }
}
