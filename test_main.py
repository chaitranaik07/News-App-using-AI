import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit

from main import NewsError, fetch_articles


class NewsTests(unittest.TestCase):
    @patch("main.urlopen")
    def test_encoded_query_and_key_in_header_only(self, opening):
        opening.return_value.__enter__.return_value = io.BytesIO(json.dumps({
            "status": "ok", "articles": [{"title": "Test headline", "url": "https://example.com/news"}]
        }).encode())
        self.assertEqual(fetch_articles("AI & science", "test-only-key")[0]["title"], "Test headline")
        request = opening.call_args.args[0]
        self.assertEqual(parse_qs(urlsplit(request.full_url).query)["q"], ["AI & science"])
        self.assertNotIn("test-only-key", request.full_url)
        self.assertEqual(request.get_header("X-api-key"), "test-only-key")
        self.assertEqual(opening.call_args.kwargs["timeout"], 15)

    @patch("main.urlopen")
    def test_missing_key_and_blank_topic_do_not_make_requests(self, opening):
        for topic, key in [("news", ""), (" ", "key")]:
            with self.assertRaises(NewsError):
                fetch_articles(topic, key)
        opening.assert_not_called()

    @patch("main.urlopen")
    def test_network_errors(self, opening):
        opening.side_effect = URLError("offline")
        with self.assertRaises(NewsError):
            fetch_articles("science", "key")

    @patch("main.urlopen")
    def test_http_error_omits_credentials(self, opening):
        opening.side_effect = HTTPError("https://example.com/?secret=key", 401, "Unauthorized", {}, None)
        with self.assertRaisesRegex(NewsError, "HTTP 401") as error:
            fetch_articles("science", "key")
        self.assertNotIn("secret=key", str(error.exception))

    @patch("main.urlopen")
    def test_invalid_api_response(self, opening):
        opening.return_value.__enter__.return_value = io.BytesIO(b'{"status":"error"}')
        with self.assertRaises(NewsError):
            fetch_articles("science", "key")


if __name__ == "__main__":
    unittest.main()
