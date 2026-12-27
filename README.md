# News Search CLI

A Python command-line utility that retrieves recent news headlines and article links by topic using NewsAPI. This is a small API-integration project; the current implementation does not use a language model or generate AI summaries.

## Run locally

Requirements: Python 3.10+ and a [NewsAPI](https://newsapi.org/) account/API key. No third-party Python libraries are required.

```bash
git clone https://github.com/chaitranaik07/News-App-using-AI.git
cd News-App-using-AI
```

Set your own API key in the current terminal (do not commit it):

```bash
# macOS / Linux
export NEWS_API_KEY="your-own-key"
python3 main.py "technology"
```

```powershell
# Windows PowerShell
$env:NEWS_API_KEY = "your-own-key"
python main.py "technology"
```

Run without the topic argument for an interactive prompt. The program prints up to 20 headline/link pairs. Availability and recent coverage depend on your NewsAPI account plan.

## Implementation

- Encodes topic queries safely and sends the API key in the request header.
- Handles missing configuration, timeouts, HTTP failures and malformed API responses.
- Does not print API keys or the authenticated request URL.

## Tests

```bash
python -m unittest -v
```

The tests mock network responses and do not require a key or use live news data.

**Developer:** [Chaitra Naik](https://github.com/chaitranaik07)
