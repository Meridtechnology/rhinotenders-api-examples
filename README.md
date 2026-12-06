# RhinoTenders Public API Examples

Official starter examples (**cURL**, **Python**, **Node.js**, **PHP**) and **Postman Collection** for integrating the [RhinoTenders Data API](https://rhinotenders.com/developers) into your CRM, ERP, business intelligence pipeline, or AI agents.

[RhinoTenders](https://rhinotenders.com) (by [SARL Merid Technology](https://meridtech.com)) tracks **1.1M+ public and private tenders in Algeria** across **185 sectors** and **17,500+ contracting authorities** (including [BAOSEM](https://rhinotenders.com/baosem) and [BOMOP](https://rhinotenders.com/bomop)), featuring:

- **11-Language AI Translation** of tender notices and attached specifications (`PDF`, `DOCX`, `XLSX`, `ODT`, `TXT`, `CSV`) + multilingual search ([explore in English](https://rhinotenders.com/en))
- **AI Decision Cockpit**: executive summaries, profile-fit scoring, and historical organization awards
- **Read-only Data REST API** (Sandbox + Production)
- **Buyer e-Sourcing Suite** on [sourcing.rhinotenders.com](https://sourcing.rhinotenders.com) (anonymous consultations and sealed bids)

## Environments

Both environments expose the exact same endpoints, parameters, and response shapes; only the base URL and Bearer token change:

| Environment | Base URL | Token | Rate Limit |
| :--- | :--- | :--- | :--- |
| **Sandbox** (self-service, no subscription required) | `https://api.rhinotenders.com/api/v1/sandbox` | 24h token (`api-sandbox`) generated in your [API dashboard](https://rhinotenders.com/dashboard/api) | 10 req/min, 250 req/day |
| **Production** | `https://api.rhinotenders.com/api/v1/data` | 1-year token (`api-client`) | 15 req/min, up to 2,500 req/day |

## Endpoints Covered

- `GET /status` - Verify token validity, environment (`sandbox` or `production`), subscription status, and remaining quota
- `GET /tenders/filters` - List available activities, locations (wilayas), statuses, and tender types
- `GET /organizations` - Search contracting authorities and public buyers
- `GET /tenders` - Search and filter tenders (`search`, `activity_id`, `location_id`, `status_id`, `tender_type`, `publish_date_start`, `publish_date_end`, `page`, `per_page`)
- `GET /tenders/{id}` - Retrieve full tender details

## Quick Start

Export your token (never commit API tokens to Git):

```bash
export RHINO_API_TOKEN="your_sandbox_or_production_token"
export RHINO_API_BASE_URL="https://api.rhinotenders.com/api/v1/sandbox"
```

### cURL
```bash
bash examples/curl/quickstart.sh
```

### Python 3
```bash
python3 examples/python/client.py
```

### Node.js (v18+)
```bash
node examples/node/client.mjs
```

### PHP (8.1+)
```bash
php examples/php/client.php
```

### Postman
Import [`postman/rhinotenders-api.postman_collection.json`](./postman/rhinotenders-api.postman_collection.json) into Postman, set the `base_url` and `token` collection variables, and run `GET /status`.

## Documentation & Resources

- [API Overview & Access Request](https://rhinotenders.com/integrations-api)
- [Interactive API Reference](https://rhinotenders.com/developers)
- [AI Agent / LLM Reference (`llms.txt`)](https://rhinotenders.com/developers/llms.txt)
- [Full Plain-Text API Spec (`llms-full.txt`)](https://rhinotenders.com/developers/llms-full.txt)
- [Algeria Public Procurement Guide (FR)](https://rhinotenders.com/marches-publics-algerie)
- [BAOSEM Energy & Mining Tenders](https://rhinotenders.com/baosem)
- [BOMOP Public Tenders](https://rhinotenders.com/bomop)
- [RhinoTenders e-Sourcing for Buyers](https://sourcing.rhinotenders.com)

## License

MIT - see [LICENSE](./LICENSE).
