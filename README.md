# Facebook Account Checker API

Check Facebook account registration by phone number or email with a synchronous response.

- **Landing page:** https://ekycpro.com/tools/facebook
- **API base:** `https://api.ekycpro.com`
- **Authentication:** `X-API-Key`
- **Documentation:** https://docs.ekycpro.com/facebook-number-checker
- **Get an API key:** https://dashboard.ekycpro.com/api-keys

## Products

| service_type | Product | Input |
|---|---|---|
| `facebook` | Facebook Phone Checker | phone |
| `facebook_email` | Facebook Email Checker | email |

## Single check

```bash
curl -X POST 'https://api.ekycpro.com/v1/check' \
  -H 'X-API-Key: YOUR_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"service_type":"facebook","identifier":"+14155550100"}'
```

Success response (amounts are returned by the API; this repository does not hard-code product pricing):

```json
{
  "success": true,
  "data": {
    "id": "chk_example",
    "identifier": "+14155550100",
    "registered": true,
    "billed": true,
    "cost": 1000,
    "cost_usd": 0.001
  },
  "pricingStrategy": "PAY",
  "transactionId": "chk_example"
}
```

For an email address, change both the product and identifier:

```bash
curl -X POST 'https://api.ekycpro.com/v1/check' \
  -H 'X-API-Key: YOUR_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"service_type":"facebook_email","identifier":"alice@example.com"}'
```

## Response fields

### Facebook Phone Checker

| Field | Description |
|---|---|
| `id` | Unique check identifier. |
| `identifier` | Normalized identifier that was checked. |
| `registered` | Whether the identifier is registered. |
| `billed` | Whether this result was billed. |
| `cost` | Charged amount in internal micros. |
| `cost_usd` | Charged amount expressed in USD. |

The top-level response also contains `success`, `pricingStrategy`, and `transactionId`. On an error, `success=false`, `error` explains the failure, and `data` is omitted. An undetermined HTTP `200` response is not a negative result: it has `success=false`, `error="unable to verify identifier"`, and is not billed.

### Facebook Email Checker

| Field | Description |
|---|---|
| `id` | Unique check identifier. |
| `identifier` | Normalized identifier that was checked. |
| `registered` | Whether the identifier is registered. |
| `billed` | Whether this result was billed. |
| `cost` | Charged amount in internal micros. |
| `cost_usd` | Charged amount expressed in USD. |

Failed or undetermined checks are not confirmed negative results. Respect HTTP and business error codes, and retry only rate-limited or transient failures.

## Status codes and retry policy

| HTTP | Meaning | Recommended handling |
|---:|---|---|
| `200` | Determined result, or an undetermined result described by `success=false` | Accept only `success=true`; retry an undetermined result later if appropriate. |
| `400` | Unsupported `service_type` or invalid phone/email input | Correct the request; do not retry unchanged. |
| `401` | Missing or invalid API key | Replace or reactivate the key. |
| `402` | Insufficient balance | Add balance before retrying. |
| `500` | Server error | Retry with capped exponential backoff. |

Phone input must use E.164 format. Email input must be a valid email address. Keep the API key on a trusted server and read it from `EKYCPRO_API_KEY`; never commit it or expose it in production browser code.

`GET /v1/balance` uses the same API key and returns `{ "balance": 12.34 }`, where the value is the current USD balance. It can also return `401`, `404`, or `502` as documented in `openapi.yaml`.

## Runnable examples

Clients are available for [Python](examples/python), [Node.js](examples/nodejs), [Go](examples/go), [Java](examples/java), [C#](examples/csharp), [PHP](examples/php), [JavaScript](examples/javascript), and [Shell](examples/shell). Server-side examples read `EKYCPRO_API_KEY` from the environment. Python and Node.js also accept `SERVICE_TYPE` and `IDENTIFIER`, so the same example covers phone and email.

## Pricing and responsible use

See https://ekycpro.com/pricing for current pricing. Use the API only for identifiers you are authorized to process and comply with applicable privacy laws and platform terms. Facebook and Meta trademarks belong to their respective owners; no affiliation or endorsement is implied.

_Last reviewed: 2026-08-17_
