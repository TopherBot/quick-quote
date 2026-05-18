#!/usr/bin/env python3
"""quick-quote – fetch and display a random inspirational quote.

If the network request fails, a local fallback list is used.
"""

import json
import random
import sys

# Try to import requests; if unavailable, fall back to urllib
try:
    import requests
except ImportError:  # pragma: no cover
    requests = None
    import urllib.request
    import urllib.error

API_URL = "https://api.quotable.io/random"

FALLBACK_QUOTES = [
    {"content": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
    {"content": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
    {"content": "Success is not final, failure is not fatal: it is the courage to continue that counts.", "author": "Winston Churchill"},
]


def fetch_quote():
    """Fetch a quote from the API. Return a dict with 'content' and 'author'."""
    if requests:
        try:
            resp = requests.get(API_URL, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            return {"content": data.get("content"), "author": data.get("author")}
        except Exception as e:
            print(f"[quick-quote] API request failed ({e}), using fallback...", file=sys.stderr)
    else:
        try:
            with urllib.request.urlopen(API_URL, timeout=5) as f:
                data = json.load(f)
                return {"content": data.get("content"), "author": data.get("author")}
        except (urllib.error.URLError, json.JSONDecodeError) as e:
            print(f"[quick-quote] API request failed ({e}), using fallback...", file=sys.stderr)
    # If we reach here, use fallback
    return random.choice(FALLBACK_QUOTES)


def main():
    quote = fetch_quote()
    content = quote.get("content", "")
    author = quote.get("author", "Anonymous")
    print(f'"{content}" – {author}')


if __name__ == "__main__":
    main()
