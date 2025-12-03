import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.io.*;
import java.net.Socket;

public class TCP_chat_client extends JFrame {

    private JTextField tfName;
    private JTextField tfInput;
    private JTextArea taChat;
    private JButton btnSend;

    private Socket socket;
    private BufferedReader in;
    private PrintWriter out;

    private String host;
    private int port;

    private Thread recvThread;

    public TCP_chat_client(String host, int port) {
        this.host = host;
        this.port = port;

        setTitle("TCP Multi Chat Client (Java)");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        buildGUI();
        pack();
        setLocationRelativeTo(null); // 화면 중앙 배치

        connectToServer();
        startReceiveThread();

        setVisible(true);
    }

    // ---------------- GUI 구성 ----------------
    private void buildGUI() {
        setLayout(new BorderLayout(5, 5));

        // 상단: 이름 입력
        JPanel topPanel = new JPanel(new BorderLayout(5, 5));
        topPanel.setBorder(BorderFactory.createEmptyBorder(5, 5, 0, 5));
        topPanel.add(new JLabel("Name: "), BorderLayout.WEST);

        tfName = new JTextField("user");
        topPanel.add(tfName, BorderLayout.CENTER);

        add(topPanel, BorderLayout.NORTH);

        // 중앙: 채팅 내용 (읽기 전용)
        taChat = new JTextArea(15, 40);
        taChat.setEditable(false);
        taChat.setLineWrap(true);
        taChat.setWrapStyleWord(true);
        JScrollPane scrollPane = new JScrollPane(taChat);
        scrollPane.setBorder(
                BorderFactory.createTitledBorder("Chat Messages")
        );
        add(scrollPane, BorderLayout.CENTER);

        // 하단: 입력 + 전송 버튼
        JPanel bottomPanel = new JPanel(new BorderLayout(5, 5));
        bottomPanel.setBorder(BorderFactory.createEmptyBorder(0, 5, 5, 5));

        tfInput = new JTextField();
        bottomPanel.add(tfInput, BorderLayout.CENTER);

        btnSend = new JButton("Send");
        bottomPanel.add(btnSend, BorderLayout.EAST);

        add(bottomPanel, BorderLayout.SOUTH);

        // 이벤트 등록
        btnSend.addActionListener(e -> sendMessage());
        tfInput.addActionListener(e -> sendMessage()); // 엔터로 전송

        // 창 닫을 때 소켓 정리
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                closeConnection();
            }
        });
    }

    // ---------------- 서버 접속 ----------------
    private void connectToServer() {
        try {
            socket = new Socket(host, port);
            in = new BufferedReader(
                    new InputStreamReader(socket.getInputStream(), "UTF-8")
            );
            out = new PrintWriter(
                    new OutputStreamWriter(socket.getOutputStream(), "UTF-8"),
                    true // auto-flush
            );
            appendMessage("[System] Connected to server: " + host + ":" + port);
        } catch (IOException e) {
            JOptionPane.showMessageDialog(
                    this,
                    "서버에 연결할 수 없습니다.\n" + e.getMessage(),
                    "Connection Error",
                    JOptionPane.ERROR_MESSAGE
            );
            System.exit(0);
        }
    }

    // ---------------- 메시지 전송 ----------------
    private void sendMessage() {
        if (socket == null || socket.isClosed()) return;

        String name = tfName.getText().trim();
        if (name.isEmpty()) {
            name = "anonymous";
        }

        String msg = tfInput.getText().trim();
        if (msg.isEmpty()) return;

        String fullMsg = name + ": " + msg;
        out.println(fullMsg);  // Python 서버로 전송

        // 내 메시지를 바로 화면에 표시하고 싶으면(선택):
        // appendMessage(fullMsg);

        tfInput.setText("");
    }

    // ---------------- 수신 스레드 ----------------
    private void startReceiveThread() {
        recvThread = new Thread(() -> {
            try {
                String line;
                while ((line = in.readLine()) != null) {
                    String finalLine = line;
                    SwingUtilities.invokeLater(() -> appendMessage(finalLine));
                }
            } catch (IOException e) {
                appendMessage("[System] Disconnected from server.");
            } finally {
                closeConnection();
            }
        });
        recvThread.setDaemon(true);
        recvThread.start();
    }

    // ---------------- 채팅창에 메시지 출력 ----------------
    private void appendMessage(String msg) {
        taChat.append(msg + "\n");
        taChat.setCaretPosition(taChat.getDocument().getLength());
    }

    // ---------------- 소켓 정리 ----------------
    private void closeConnection() {
        try {
            if (socket != null && !socket.isClosed()) socket.close();
        } catch (IOException ignored) {
        }
    }

    // ---------------- 실행 ----------------
    public static void main(String[] args) {
        // 필요하면 여기서 host/port 수정
        SwingUtilities.invokeLater(() -> new TCP_chat_client("127.0.0.1", 2500));
    }
}