#!/usr/bin/env python3
"""iWenCai (同花顺问财) OpenAPI Query Script.

Queries the iWenCai comprehensive search API for financial news and data.
API key is read from the IWENCAI_API_KEY environment variable.
"""

import json
import os
import secrets
import sys
import urllib.request
import urllib.error


BASE_URL = os.environ.get("IWENCAI_BASE_URL", "https://openapi.iwencai.com")
API_KEY = os.environ.get("IWENCAI_API_KEY", "")


def generate_trace_id() -> str:
    """Generate a 64-character hex trace ID."""
    return secrets.token_hex(32)


def search(query: str, channels: list = None) -> dict:
    """Search iWenCai for financial news/data.

    Args:
        query: Natural language search query
        channels: List of channels, default ["news"]

    Returns:
        API response as dict
    """
    if not API_KEY:
        return {"error": "IWENCAI_API_KEY not set. 请前往 https://openapi.iwencai.com 注册并申请 API Key，然后设置为环境变量: export IWENCAI_API_KEY='你的API Key'"}

    if channels is None:
        channels = ["news"]

    url = f"{BASE_URL}/v1/comprehensive/search"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
        "X-Claw-Call-Type": "normal",
        "X-Claw-Skill-Id": "news-search",
        "X-Claw-Skill-Version": "1.0.0",
        "X-Claw-Plugin-Id": "none",
        "X-Claw-Plugin-Version": "none",
        "X-Claw-Trace-Id": generate_trace_id(),
    }
    body = json.dumps({
        "channels": channels,
        "app_id": "AIME_SKILL",
        "query": query,
    }).encode("utf-8")

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}: {e.reason}", "body": e.read().decode("utf-8", errors="replace")}
    except urllib.error.URLError as e:
        return {"error": f"Connection error: {e.reason}"}


def main():
    """CLI entry point."""
    import argparse
    parser = argparse.ArgumentParser(description="iWenCai Financial Search")
    parser.add_argument("query", nargs="?", help="Search query")
    parser.add_argument("--query", "-q", dest="query_str", help="Search query (alternative)")
    parser.add_argument("--channels", "-c", nargs="+", default=["news"], help="Channels (default: news)")
    parser.add_argument("--json", "-j", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    query_text = args.query or args.query_str
    if not query_text:
        parser.print_help()
        sys.exit(1)

    result = search(query_text, args.channels)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    if "error" in result:
        print(f"Error: {result['error']}")
        sys.exit(1)

    data = result.get("data", [])
    print(f"--- iWenCai Results ({len(data)} items) for: {query_text} ---\n")
    for item in data:
        title = item.get("title", "")
        summary = item.get("summary", "")[:500]
        date = item.get("publish_date", "")
        source = item.get("extra", {}).get("publish_source", "")
        url = item.get("url", "")
        print(f"📰 {title}")
        print(f"   来源: {source} | 日期: {date}")
        print(f"   {summary[:300]}")
        print(f"   URL: {url}")
        print()


if __name__ == "__main__":
    main()
