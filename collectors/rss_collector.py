# collectors/rss_collector.py

from newsapi import NewsApiClient
from config import NEWSAPI_KEY

newsapi = NewsApiClient(api_key=NEWSAPI_KEY)

def fetch_rss_news() -> dict:
    """NewsAPI top headlines로 카테고리별 뉴스 수집"""
    result = {}

    # ─── 크립토 ───────────────────────────────
    try:
        crypto = newsapi.get_everything(
            q="bitcoin OR ethereum OR crypto",
            language="en",
            sort_by="publishedAt",
            page_size=5,
        )
        articles = crypto.get("articles", [])
        result["크립토"] = [
            {
                "title"   : a["title"],
                "summary" : a["description"] or "",
                "link"    : a["url"],
                "category": "크립토",
                "source"  : a["source"]["name"],
            }
            for a in articles
            if a["title"] != "[Removed]"
        ]
        print(f"[수집 완료] 크립토: {len(result['크립토'])}개")
    except Exception as e:
        print(f"[크립토 오류]: {e}")
        result["크립토"] = []

    # ─── 주식/경제 ────────────────────────────
    try:
        stock = newsapi.get_top_headlines(
            category="business",
            language="en",
            country="us",
            page_size=5,
        )
        articles = stock.get("articles", [])
        result["주식/경제"] = [
            {
                "title"   : a["title"],
                "summary" : a["description"] or "",
                "link"    : a["url"],
                "category": "주식/경제",
                "source"  : a["source"]["name"],
            }
            for a in articles
            if a["title"] != "[Removed]"
        ]
        print(f"[수집 완료] 주식/경제: {len(result['주식/경제'])}개")
    except Exception as e:
        print(f"[주식/경제 오류]: {e}")
        result["주식/경제"] = []

    # ─── 기술/AI ──────────────────────────────
    try:
        tech = newsapi.get_top_headlines(
            category="technology",
            language="en",
            country="us",
            page_size=5,
        )
        articles = tech.get("articles", [])
        result["기술/AI"] = [
            {
                "title"   : a["title"],
                "summary" : a["description"] or "",
                "link"    : a["url"],
                "category": "기술/AI",
                "source"  : a["source"]["name"],
            }
            for a in articles
            if a["title"] != "[Removed]"
        ]
        print(f"[수집 완료] 기술/AI: {len(result['기술/AI'])}개")
    except Exception as e:
        print(f"[기술/AI 오류]: {e}")
        result["기술/AI"] = []

    return result