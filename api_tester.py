#!/usr/bin/env python3
"""
Simple CLI to send GET request to a URL and pretty-print JSON.
Useful for quick API checks (e.g. health, public APIs).
Usage: python api_tester.py [URL]
"""

import json
import sys
import requests

DEFAULT_URL = "https://jsonplaceholder.typicode.com/posts/1"


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        print(json.dumps(data, indent=2, ensure_ascii=False))
        print(f"\n# Status: {resp.status_code}")
    except requests.RequestException as e:
        print(f"Request error: {e}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Response is not JSON: {e}", file=sys.stderr)
        print(resp.text[:500])
        sys.exit(1)


if __name__ == "__main__":
    main()
