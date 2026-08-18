import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

public class FacebookChecker {
    public static void main(String[] args) throws Exception {
        String apiKey = System.getenv("EKYCPRO_API_KEY");
        if (apiKey == null) throw new IllegalStateException("Set EKYCPRO_API_KEY");
        String body = "{\"service_type\":\"facebook\",\"identifier\":\"+14155550100\"}";
        HttpRequest request = HttpRequest.newBuilder(URI.create("https://api.ekycpro.com/v1/check"))
            .header("X-API-Key", apiKey)
            .header("Content-Type", "application/json")
            .POST(HttpRequest.BodyPublishers.ofString(body))
            .build();
        HttpResponse<String> response = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.ofString());
        if (response.statusCode() >= 300) throw new IllegalStateException(response.body());
        System.out.println(response.body());
    }
}
