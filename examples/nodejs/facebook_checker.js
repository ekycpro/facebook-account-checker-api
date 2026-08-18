const apiKey = process.env.EKYCPRO_API_KEY;
if (!apiKey) throw new Error("Set EKYCPRO_API_KEY");

const baseUrl = process.env.API_BASE_URL || "https://api.ekycpro.com";
const body = {
  service_type: process.env.SERVICE_TYPE || "facebook",
  identifier: process.env.IDENTIFIER || "+14155550100",
};

const response = await fetch(`${baseUrl}/v1/check`, {
  method: "POST",
  headers: { "X-API-Key": apiKey, "Content-Type": "application/json" },
  body: JSON.stringify(body),
});
if (!response.ok) throw new Error(await response.text());
console.log(await response.json());
