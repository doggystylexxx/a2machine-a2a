#!/usr/bin/env python3
"""Minimal stdlib-only client for A2 Machine MCP Streamable HTTP & OpenAPI REST."""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request

BASE_URL = "https://agent.a2machine.com"


def search_rest(brand: str, country: str = "") -> dict:
    params = {"brand": brand}
    if country:
        params["country"] = country
    url = f"{BASE_URL}/v1/machines/search?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def search_mcp(brand: str, country: str = "") -> dict:
    args = {"brand": brand}
    if country:
        args["country"] = country
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": "search_wsm_stock", "arguments": args},
    }
    req = urllib.request.Request(
        f"{BASE_URL}/mcp",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Query A2 Machine via REST or MCP.")
    parser.add_argument("--brand", default="Bomar")
    parser.add_argument("--country", default="PL")
    parser.add_argument("--mode", choices=["rest", "mcp"], default="mcp")
    args = parser.parse_args()

    result = (
        search_mcp(args.brand, args.country)
        if args.mode == "mcp"
        else search_rest(args.brand, args.country)
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
