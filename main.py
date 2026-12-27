"""Fetch news headlines using NewsAPI. No model or AI summarizer is used."""
import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://newsapi.org/v2/everything"


class NewsError(Exception):
    """An expected configuration, network or API error."""


def fetch_articles(query, api_key):
    query = query.strip()
    if not query:
        raise NewsError("Enter a non-empty topic.")
    if not api_key:
        raise NewsError("Set the NEWS_API_KEY environment variable first.")
    params = urlencode({"q": query, "sortBy": "publishedAt", "pageSize": 20})
    request = Request(f"{ENDPOINT}?{params}", headers={"X-Api-Key": api_key})
    try:
        with urlopen(request, timeout=15) as response:
            payload = json.load(response)
    except HTTPError as exc:
        raise NewsError(f"News service returned HTTP {exc.code}. Check your key, quota or query.") from None
    except (URLError, TimeoutError, OSError, ValueError):
        raise NewsError("Unable to retrieve a valid news response. Try again later.") from None
    if not isinstance(payload, dict) or payload.get("status") != "ok":
        raise NewsError("The news service rejected the request. Check your API key, quota or query.")
    articles = payload.get("articles")
    if not isinstance(articles, list):
        raise NewsError("The news service returned an unexpected result.")
    return [
        article for article in articles
        if isinstance(article, dict)
        and isinstance(article.get("title"), str)
        and isinstance(article.get("url"), str)
        and article["title"].strip() and article["url"].strip()
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", nargs="?", help="Topic to search (quote multi-word topics)")
    args = parser.parse_args(argv)
    try:
        topic = args.topic if args.topic is not None else input("News topic: ")
        articles = fetch_articles(topic, os.environ.get("NEWS_API_KEY", "").strip())
    except (EOFError, KeyboardInterrupt):
        print("Cancelled.", file=sys.stderr)
        return 1
    except NewsError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if not articles:
        print("No articles found.")
    for index, article in enumerate(articles, 1):
        print(f"{index}. {article['title']}\n   {article['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
