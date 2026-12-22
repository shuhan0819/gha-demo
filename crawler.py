import csv
import datetime as dt
import os

import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/"  # 練習用網站
OUT = "data/quotes.csv"
TOKEN = os.environ.get("API_TOKEN", "")


def main():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    resp = requests.get(URL, headers=headers, timeout=10)
    q = BeautifulSoup(resp.text, "html.parser").select_one(".quote")
    text = q.select_one(".text").get_text(strip=True)
    author = q.select_one(".author").get_text(strip=True)
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    os.makedirs("data", exist_ok=True)
    with open(OUT, "a", newline="", encoding="utf-8") as f:
        row = [now.isoformat(timespec="minutes"), author, text]
        csv.writer(f).writerow(row)
    print("已寫入:", author)


if __name__ == "__main__":
    main()
