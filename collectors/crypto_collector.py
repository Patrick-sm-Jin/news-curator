# collectors/crypto_collector.py

import requests
from config import KEYWORDS

def fetch_crypto_news() -> list:
    """CryptoCompare API로 크립토 뉴스 수집 (무료, API 키 불필요)"""
    url = "https://min-api.cryptocompare.com/data/v2/news/?lang=EN"
    articles = []

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        for item in data.get("Data", [])[:20]:  # 최신 20개 검토
            title    = item.get("title", "")
            body     = item.get("body", "")
            link     = item.get("url", "")
            source   = item.get("source", "")

            # 키워드 필터
            text = (title + body).lower()
            crypto_keywords = ["bitcoin", "btc", "ethereum", "eth",
                                "crypto", "blockchain", "altcoin"]
            if not any(kw in text for kw in crypto_keywords):
                continue

            articles.append({
                "title"   : title,
                "summary" : body[:200],
                "link"    : link,
                "category": "크립토",
                "source"  : source,
            })

    except Exception as e:
        print(f"[크립토 뉴스 오류]: {e}")

    print(f"[수집 완료] 크립토(CC): {len(articles)}개")
    return articles[:5]  # 최대 5개