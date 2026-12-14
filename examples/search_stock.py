#!/usr/bin/env python3
"""Minimal zero-dependency Python client for the A2 Machine A2A v1.0 endpoint."""

from __future__ import annotations

import argparse
import json
import urllib.request
import uuid

ENDPOINT = "https://agent.a2machine.com/"


def send_message(data: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": str(uuid.uuid4()),
        "method": "SendMessage",
        "params": {
            "message": {
                "messageId": str(uuid.uuid4()),
                "role": "ROLE_USER",
                "parts": [{"data": data, "mediaType": "application/json"}],
            }
        },
    }
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "A2A-Version": "1.0",
            "User-Agent": "a2machine-a2a-example/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Query A2 Machine A2A v1.0 live WSM stock.")
    parser.add_argument("--brand", help="Machine manufacturer / brand")
    parser.add_argument("--model", help="Machine model")
    parser.add_argument("--year-min", type=int, help="Minimum production year")
    parser.add_argument("--category", help="Machinery category")
    parser.add_argument("--country", help="Country name or ISO-2 code (e.g. PL, DE)")
    parser.add_argument("--details", metavar="MACHINE_ID", help="Fetch details for a machine_id (e.g. wsm-2327)")
    args = parser.parse_args()

    if args.details:
        query = {"skill": "get_wsm_machine_details", "machine_id": args.details}
    else:
        query = {
            k: v
            for k, v in {
                "brand": args.brand,
                "model": args.model,
                "year_min": args.year_min,
                "category": args.category,
                "country": args.country,
            }.items()
            if v is not None
        }
        if not query:
            query = {"brand": "Bomar", "country": "PL"}

    rpc = send_message(query)
    artifacts = rpc.get("result", {}).get("task", {}).get("artifacts", [])
    if artifacts:
        data_part = next((p["data"] for p in artifacts[0]["parts"] if "data" in p), rpc)
        print(json.dumps(data_part, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(rpc, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
