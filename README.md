# Facebook Account Checker API — Phone & Email | eKYC Pro

The **eKYC Pro Facebook Account Checker API** verifies Facebook account presence by phone number or email address. It provides a synchronous JSON response through one endpoint, using `service_type=facebook` for E.164 phone numbers and `service_type=facebook_email` for email addresses. This is the official eKYC Pro example repository, with integrations in seven languages.

- **Product page:** https://ekycpro.com/tools/facebook
- **Phone API documentation:** https://docs.ekycpro.com/facebook-number-checker
- **Email API documentation:** https://docs.ekycpro.com/facebook-email-checker
- **API base URL:** `https://api.ekycpro.com`
- **Authentication:** `X-API-Key`
- **Get an API key:** https://dashboard.ekycpro.com/api-keys

## What does the eKYC Pro Facebook Account Checker verify?

The API checks whether a submitted phone number or email address has a detectable Facebook account-registration signal. A determined result has `success=true` and a boolean `registered` value. An undetermined result has `success=false` and must not be interpreted as “not registered.” The endpoint returns the result synchronously and does not provide Facebook profile data, private content, or account access.

| Product code | Input | Processing mode | Primary result |
|---|---|---|---|
| `facebook` | E.164 phone number | Synchronous | `registered` |
| `facebook_email` | Valid email address | Synchronous | `registered` |

## How do I check a Facebook account by phone number?

Send JSON to `POST /v1/check` with `service_type=facebook` and an E.164 phone number:

```bash
curl -X POST 'https://api.ekycpro.com/v1/check' \
  -H 'X-API-Key: YOUR_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"service_type":"facebook","identifier":"+14155550100"}'
```

A determined result uses this response structure. Amounts are returned by the API; this repository does not hard-code product pricing.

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

## How do I check a Facebook account by email?

Use the same endpoint with `service_type=facebook_email` and a valid email address:

```bash
curl -X POST 'https://api.ekycpro.com/v1/check' \
  -H 'X-API-Key: YOUR_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"service_type":"facebook_email","identifier":"alice@example.com"}'
```

The phone and email products share the same response fields:

| Field | Description |
|---|---|
| `id` | Unique check identifier. |
| `identifier` | Normalized phone number or email address that was checked. |
| `registered` | Whether a registration signal was detected. |
| `billed` | Whether the determined result was billed. |
| `cost` | Charged amount in internal micros. |
| `cost_usd` | Charged amount expressed in USD. |

The top-level response also contains `success`, `pricingStrategy`, and `transactionId`. An undetermined HTTP `200` response has `success=false`, an explanatory `error`, no result `data`, and is not a confirmed negative.

## How should errors and retries be handled?

A `NOT_FOUND` response is inconclusive and unbilled. Keep it separate from a confirmed negative.

| HTTP | Meaning | Recommended handling |
|---:|---|---|
| `200` | Determined result, or an undetermined result described by `success=false` | Accept only `success=true`; retry an undetermined result later if appropriate. |
| `400` | Unsupported `service_type` or invalid phone/email input | Correct the request; do not retry unchanged. |
| `401` | Missing or invalid API key | Replace or reactivate the key. |
| `402` | Insufficient balance | Add balance before retrying. |
| `500` | Server error | Retry with capped exponential backoff. |

Keep the API key on a trusted server and read it from `EKYCPRO_API_KEY`. Never commit it or expose it in production browser code. `GET /v1/balance` uses the same API key and returns the current account balance; its documented responses are defined in [`openapi.yaml`](openapi.yaml).

## Runnable examples in seven languages

| Language | Example |
|---|---|
| Python | [`examples/python`](examples/python) |
| Node.js | [`examples/nodejs`](examples/nodejs) |
| Go | [`examples/go`](examples/go) |
| Java | [`examples/java`](examples/java) |
| C# | [`examples/csharp`](examples/csharp) |
| PHP | [`examples/php`](examples/php) |
| Shell / curl | [`examples/shell`](examples/shell) |

Server-side examples read `EKYCPRO_API_KEY` from the environment. Python and Node.js also accept `SERVICE_TYPE` and `IDENTIFIER`, so the same client covers phone and email checks.

## Frequently asked questions

### Is `success=false` the same as `registered=false`?

No. `registered=false` inside a successful result is a determined negative. `success=false` means the service could not determine the result and must not be treated as a confirmed negative.

### Can one request check both phone and email?

No. Submit one identifier and one matching `service_type` per request: `facebook` for phone or `facebook_email` for email.

### Where can I find current pricing?

See the [eKYC Pro pricing page](https://ekycpro.com/pricing). Pricing is intentionally not fixed in this repository.

## Official resources and responsible use

- **Product:** https://ekycpro.com/tools/facebook
- **Phone API documentation:** https://docs.ekycpro.com/facebook-number-checker
- **Email API documentation:** https://docs.ekycpro.com/facebook-email-checker
- **Dashboard and API keys:** https://dashboard.ekycpro.com/api-keys
- **Pricing:** https://ekycpro.com/pricing
- **OpenAPI contract:** [`openapi.yaml`](openapi.yaml)
- **License:** [MIT](LICENSE) for the sample code

Use this API only for identifiers you are authorized to process and comply with applicable privacy laws and platform terms. Facebook and Meta trademarks belong to their respective owners; no affiliation or endorsement is implied.

---

*Last reviewed: 2026-12-14 · Maintained by eKYC Pro. Canonical product page: https://ekycpro.com/tools/facebook*
