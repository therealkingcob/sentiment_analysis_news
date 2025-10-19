import requests

api_key = "b22a4e6ef549430990f204e3f5624c4c"
query = "AAPL"
from_date = "2025-10-01"
to_date = "2025-10-01"

url = f"https://newsapi.org/v2/everything?q={query}&from={from_date}&to={to_date}&sortBy=popularity&apiKey={api_key}"
articles = requests.get(url).json()

for a in articles["articles"]:
    print(a["title"], "-", a["publishedAt"])
