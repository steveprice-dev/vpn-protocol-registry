#!/usr/bin/env python3
"""Check source URL reachability without treating reachability as factual validation."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import date

from common import AS_OF, load_supporting


def check(source, timeout: float) -> dict:
    request = urllib.request.Request(source["url"], headers={"User-Agent": "vpn-protocol-registry-source-check/1.0"}, method="GET")
    started = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=timeout, context=ssl.create_default_context()) as response:
            status = response.status
            final_url = response.geturl()
            response.read(256)
        state = "reachable" if status < 400 else "http_error"
        detail = None
    except urllib.error.HTTPError as exc:
        status, final_url, state, detail = exc.code, exc.geturl(), "http_error", str(exc.reason)
    except Exception as exc:  # Network/TLS failures must remain visible in the report.
        status, final_url, state, detail = None, source["url"], "network_error", f"{type(exc).__name__}: {exc}"
    return {"id": source["id"], "state": state, "status": status, "url": source["url"], "final_url": final_url, "seconds": round(time.monotonic() - started, 3), "detail": detail}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="Exit nonzero for any HTTP or network error")
    args = parser.parse_args()
    sources = load_supporting("sources.json", "sources")
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        results = list(executor.map(lambda source: check(source, args.timeout), sources))
    results.sort(key=lambda item: item["id"])
    report = {"checked_on": date.today().isoformat(), "registry_as_of": AS_OF, "warning": "URL reachability does not verify a source's claims or detect silent content changes.", "summary": {}, "results": results}
    for state in ("reachable", "http_error", "network_error"):
        report["summary"][state] = sum(item["state"] == state for item in results)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for item in results:
            suffix = f" HTTP {item['status']}" if item["status"] is not None else f" {item['detail']}"
            print(f"{item['state']:13} {item['id']}{suffix}")
        print(json.dumps(report["summary"], sort_keys=True))
    return 1 if args.strict and any(item["state"] != "reachable" for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
