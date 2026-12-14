# A2 Machine — WSM Public Stock Agent (A2A v1.0)

Public documentation, agent card, and minimal client examples for the **A2 Machine** Agent-to-Agent (A2A v1.0) endpoint operated by **Spartacus Machinery Sp. z o.o.**

- **Documentation:** https://a2machine.com/agents
- **Public Agent Card (`.well-known`):** https://agent.a2machine.com/.well-known/agent-card.json
- **JSON-RPC 2.0 Endpoint:** https://agent.a2machine.com/
- **Health Endpoint:** https://agent.a2machine.com/healthz
- **LLM Directory:** https://a2machine.com/llms.txt

## Skills

### Public (Read-Only, Zero Auth, Zero LLM)
1. **`search_wsm_stock`** — Deterministically filter 1,150+ live public used industrial machinery listings from WeSellMachines.com by `brand`, `model`, `year_min`, `category`, and `country` (or free text). Returns up to 10 verified snapshot matches with canonical URLs and explicit `freshness`, or `matches: []` when no match exists.
2. **`get_wsm_machine_details`** — Retrieve public listing metadata and sanitized technical summary by `machine_id` (e.g. `wsm-2327`).

### Partner-Only (`X-API-Key` + `GetExtendedAgentCard`)
3. **`register_machine_inquiry`** — Submit an idempotent structured buyer inquiry for a verified `machine_id` into our human-reviewed engineering queue (`PENDING_HUMAN_REVIEW`, zero automated emails). Contact `marcin@a2machine.com` to request a partner API key.

## Quick Start (cURL)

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

## Quick Start (Python)

See [`examples/search_stock.py`](examples/search_stock.py) (stdlib-only Python 3.11+, zero external dependencies).

```bash
python3 examples/search_stock.py --brand Bomar --country PL
python3 examples/search_stock.py --details wsm-2327
```

## License

MIT — see [`LICENSE`](LICENSE).
