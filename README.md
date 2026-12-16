# A2 Machine — WSM Public Stock & RFQ Agent (A2A v1.0 · MCP · OpenAPI 3.1 · Poppy 1.0)

Public documentation, discovery manifests, and minimal client examples for the **A2 Machine** multi-protocol industrial machinery agent operated by **Spartacus Machinery Sp. z o.o.**

## Discovery & Endpoints

- **Documentation:** https://a2machine.com/agents
- **A2A v1.0 Agent Card:** https://agent.a2machine.com/.well-known/agent-card.json (mirror: https://a2machine.com/.well-known/agent-card.json)
- **A2A v1.0 JSON-RPC 2.0 Endpoint:** https://agent.a2machine.com/
- **MCP (Streamable HTTP) Endpoint:** https://agent.a2machine.com/mcp
- **OpenAPI 3.1 Schema:** https://agent.a2machine.com/openapi.json
- **Poppy 1.0 Manifest:** https://a2machine.com/.well-known/poppy.json (also at https://agent.a2machine.com/.well-known/poppy.json)
- **Health Endpoint:** https://agent.a2machine.com/healthz
- **LLM Directory:** https://a2machine.com/llms.txt

## Capabilities / Tools

### Public Read-Only (Zero Auth, Deterministic Snapshot)
1. **`search_wsm_stock`** (`GET /v1/machines/search`) — Filter 1,150+ live public used industrial machinery listings from WeSellMachines.com by `brand`, `model`, `year_min`, `category`, and `country` (or free-text `q`). Returns up to 10 verified snapshot matches with canonical URLs and explicit `freshness`, or `matches: []` when no match exists.
2. **`get_wsm_machine_details`** (`GET /v1/machines/{machine_id}`) — Retrieve public listing metadata and sanitized technical summary by `machine_id` (e.g. `wsm-2327`).
3. **`list_sourcing_now`** (`GET /v1/sourcing-now`) — Read-only beacon of machinery brands, models, and minimum years buyers are actively sourcing right now.

### Public Intake (Human-in-the-Loop)
4. **`submit_rfq`** (`POST /v1/rfq` / MCP tool `submit_rfq`) — Submit a buyer Request for Quote (RFQ) for a verified `machine_id` or desired machine specs. Enters human engineering review (`PENDING_HUMAN_REVIEW`) and returns a `reference_id` and `status_url` (zero automated emails to sellers).
5. **`submit_sourcing_offer`** (A2A) — Open intake for dealers/brokers to submit a machine matching an active `sourcing-now` request.

### Partner-Only (`X-API-Key` + `GetExtendedAgentCard`)
6. **`register_machine_inquiry`** — Idempotent B2B partner inquiry handoff into our CRM pipeline. Contact `marcin@a2machine.com` to request a partner API key.

## Quick Start

### MCP (Streamable HTTP)
```bash
curl -sS -X POST https://agent.a2machine.com/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "search_wsm_stock",
      "arguments": {"brand": "Bomar", "country": "PL"}
    }
  }'
```

### OpenAPI 3.1 REST
```bash
curl -sS "https://agent.a2machine.com/v1/machines/search?brand=Bomar&country=PL"
```

### A2A v1.0 (cURL)
```bash
curl -sS -X POST https://agent.a2machine.com/ \
  -H "Content-Type: application/json" \
  -H "A2A-Version: 1.0" \
  -d '{
    "jsonrpc": "2.0",
    "id": "demo-1",
    "method": "SendMessage",
    "params": {
      "message": {
        "messageId": "11111111-1111-4111-8111-111111111111",
        "role": "ROLE_USER",
        "parts": [
          {
            "data": {"brand": "Bomar", "country": "PL"},
            "mediaType": "application/json"
          }
        ]
      }
    }
  }'
```

### Python (stdlib-only)
```bash
python3 examples/search_stock.py --brand Bomar --country PL
python3 examples/mcp_and_rest.py --mode mcp --brand Bomar --country PL
python3 examples/mcp_and_rest.py --mode rest --brand Bomar --country PL
```

## License

MIT — see [`LICENSE`](LICENSE).
