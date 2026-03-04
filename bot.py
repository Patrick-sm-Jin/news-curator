# bot.py

import asyncio
import telegram
from datetime import datetime
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

SENTIMENT_EMOJI = {
    "긍정": "🟢",
    "부정": "🔴",
    "중립": "🟡",
}

CATEGORY_EMOJI = {
    "크립토"  : "₿",
    "주식/경제": "📈",
    "기술/AI" : "🤖",
}

def format_message(analyzed_news: dict) -> list:
    now = datetime.now().strftime("%Y/%m/%d %H:%M")
    messages = []

    header = f"📰 <b>AI 뉴스 브리핑</b>\n<code>{now}</code>\n{'─' * 20}"
    messages.append(header)

    for category, articles in analyzed_news.items():
        if not articles:
            continue

        cat_emoji = CATEGORY_EMOJI.get(category, "📌")
        block = f"\n{cat_emoji} <b>{category}</b>\n"

        for i, article in enumerate(articles, 1):
            sentiment  = article.get("sentiment", "중립")
            emoji      = SENTIMENT_EMOJI.get(sentiment, "🟡")
            title      = article.get("title", "")[:50]
            ai_summary = article.get("ai_summary", "")
            impact     = article.get("impact", "")
            link       = article.get("link", "")

            block += f"\n{i}. {emoji} <b>{title}</b>\n"
            block += f"📝 {ai_summary}\n"
            block += f"💡 {impact}\n"
            block += f'🔗 <a href="{link}">원문 보기</a>\n'

        messages.append(block)

    footer = f"\n{'─' * 20}\n<i>Powered by Claude AI • Trading System</i>"
    messages.append(footer)

    return messages


async def send_telegram(analyzed_news: dict):
    bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)
    messages = format_message(analyzed_news)

    try:
        for msg in messages:
            await bot.send_message(
                chat_id=TELEGRAM_CHAT_ID,
                text=msg,
                parse_mode="HTML",
                disable_web_page_preview=True,
            )
            await asyncio.sleep(0.5)
        print("[텔레그램] 발송 완료!")

    except Exception as e:
        print(f"[텔레그램 오류]: {e}")


def send(analyzed_news: dict):
    asyncio.run(send_telegram(analyzed_news))