# analyzer.py

import anthropic
from config import ANTHROPIC_API_KEY

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def analyze_news(articles: list) -> list:
    """Claude API로 뉴스 요약 + 감성 분석"""
    if not articles:
        return []

    analyzed = []

    for article in articles:
        title   = article.get("title", "")
        summary = article.get("summary", "")
        category = article.get("category", "")

        prompt = f"""아래 뉴스를 분석해줘.

제목: {title}
내용: {summary}

다음 형식으로 답해줘 (다른 말 없이 딱 이 형식만):
요약: (2줄 이내로 핵심만)
감성: 긍정 / 부정 / 중립 중 하나
투자영향: (트레이더 입장에서 한 줄 코멘트)"""

        try:
            response = client.messages.create(
                model="claude-opus-4-6",
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}]
            )

            result_text = response.content[0].text.strip()

            # 파싱
            lines = result_text.split("\n")
            parsed = {"요약": "", "감성": "중립", "투자영향": ""}
            for line in lines:
                for key in parsed:
                    if line.startswith(f"{key}:"):
                        parsed[key] = line.replace(f"{key}:", "").strip()

            analyzed.append({
                **article,
                "ai_summary"  : parsed["요약"],
                "sentiment"   : parsed["감성"],
                "impact"      : parsed["투자영향"],
            })

            print(f"[분석 완료] {title[:30]}... → {parsed['감성']}")

        except Exception as e:
            print(f"[분석 오류] {title[:30]}: {e}")
            # 분석 실패해도 원본은 포함
            analyzed.append({
                **article,
                "ai_summary": summary[:100],
                "sentiment" : "중립",
                "impact"    : "-",
            })

    return analyzed