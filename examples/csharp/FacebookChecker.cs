using System;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;

class FacebookChecker
{
    static async Task Main()
    {
        var apiKey = Environment.GetEnvironmentVariable("EKYCPRO_API_KEY")
            ?? throw new Exception("Set EKYCPRO_API_KEY");
        using var client = new HttpClient();
        client.DefaultRequestHeaders.Add("X-API-Key", apiKey);
        var content = new StringContent("{\"service_type\":\"facebook\",\"identifier\":\"+14155550100\"}", Encoding.UTF8, "application/json");
        var response = await client.PostAsync("https://api.ekycpro.com/v1/check", content);
        var body = await response.Content.ReadAsStringAsync();
        response.EnsureSuccessStatusCode();
        Console.WriteLine(body);
    }
}
