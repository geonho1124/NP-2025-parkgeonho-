import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class EchoRequest {
    public static final int MAX_N = 1000;

    private final int n;
    private final String message;

    public EchoRequest(int n, String message) {
        this.n = n;
        this.message = message;
    }

    public int getN() {
        return n;
    }

    public String getMessage() {
        return message;
    }

    // 아주 단순한 JSON Line 파서: {"n": 3, "message": "hello"} 형태만 처리
    public static EchoRequest fromJsonLine(String line) throws IllegalArgumentException {
        if (line == null) throw new IllegalArgumentException("Invalid JSON: null");

        // 공백 제거 (양끝)
        String s = line.trim();

        // n 추출
        Pattern pn = Pattern.compile("\"n\"\\s*:\\s*(\\d+)");
        Matcher mn = pn.matcher(s);
        if (!mn.find()) throw new IllegalArgumentException("Invalid JSON: missing 'n'");
        int n = Integer.parseInt(mn.group(1));
        if (n < 1 || n > MAX_N) {
            throw new IllegalArgumentException("'n' must be between 1 and " + MAX_N);
        }

        // message 추출 (따옴표 안의 내용)
        Pattern pm = Pattern.compile("\"message\"\\s*:\\s*\"([^\"]*)\"");
        Matcher mm = pm.matcher(s);
        if (!mm.find()) throw new IllegalArgumentException("Invalid JSON: missing 'message'");
        String message = mm.group(1);

        return new EchoRequest(n, message);
    }
}
