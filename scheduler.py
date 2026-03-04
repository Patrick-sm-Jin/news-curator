# scheduler.py

from collectors.rss_collector import fetch_rss_news
from collectors.crypto_collector import fetch_crypto_news
from analyzer import analyze_news
from bot import send
from datetime import datetime
from config import SCHEDULE_TIMES

def run_pipeline():
    print(f"\n{'='*40}")
    print(f"[시작] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*40}")

    # 1. 뉴스 수집
    print("\n📡 뉴스 수집 중...")
    rss_news    = fetch_rss_news()       # WSJ RSS (주식/경제, 기술/AI)
    crypto_news = fetch_crypto_news()    # CryptoCompare (크립토 보조)

    # NewsAPI 크립토랑 병합
    if "크립토" in rss_news:
        rss_news["크립토"] = rss_news["크립토"] + crypto_news
    else:
        rss_news["크립토"] = crypto_news

    # 2. AI 분석
    print("\n🤖 Claude 분석 중...")
    analyzed_news = {}
    for category, articles in rss_news.items():
        if articles:
            analyzed_news[category] = analyze_news(articles)

    # 3. 텔레그램 발송
    print("\n📨 텔레그램 발송 중...")
    send(analyzed_news)

    print(f"\n[완료] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*40}\n")


def start_scheduler():
    """스케줄 등록 및 실행"""
    for t in SCHEDULE_TIMES:
        schedule.every().day.at(t).do(run_pipeline)
        print(f"[스케줄 등록] 매일 {t} 실행")

    print("\n⏰ 스케줄러 시작 — 종료하려면 Ctrl+C\n")

    while True:
        schedule.run_pending()
        time.sleep(30)