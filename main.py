import requests
query = input("what type of news are you interested today:") 
api = "048d32ccbb9f4886bf10bec59902fd2c"

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-10-26&sortBy=publishedAt&apiKey={api}"

print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index + 1,article["title"],article["url"])
    print("\n********************\n")