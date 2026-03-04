# 📰 AI 뉴스 큐레이션 봇

> 매일 아침 7시, 크립토·주식·경제·기술 뉴스를 자동 수집하고 Claude AI가 요약 + 감성 분석해서 텔레그램으로 발송하는 자동화 시스템

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Claude AI](https://img.shields.io/badge/Claude-AI-orange?style=flat-square)
![Telegram](https://img.shields.io/badge/Telegram-Bot-2CA5E0?style=flat-square&logo=telegram)

---

## 📌 프로젝트 개요

트레이딩 자동화 시스템 포트폴리오의 일환으로 제작된 뉴스 큐레이션 봇입니다.
WSJ RSS 피드와 CryptoCompare API로 뉴스를 수집하고, Claude AI가 요약 및 감성 분석 후 텔레그램으로 자동 발송합니다.

### 🔗 트레이딩 시스템과의 연결
```
뉴스 큐레이션봇 (현재)
    ↓
RAG 트레이딩 리서치봇 (다음)
    ↓
자율 트레이딩 시스템 P4 전략 최적화에 통합
```

---

## ✨ 주요 기능

- **자동 뉴스 수집** — WSJ RSS (주식/경제, 기술/AI) + CryptoCompare (크립토)
- **AI 요약 + 감성 분석** — Claude API로 각 뉴스를 2줄 요약 및 긍정/부정/중립 분류
- **투자 영향 코멘트** — 트레이더 관점의 한 줄 코멘트 자동 생성
- **텔레그램 자동 발송** — 매일 오전 7시 자동 발송
- **스케줄러** — 1회 실행 / 스케줄 모드 선택 가능

---

## 🛠 기술 스택

| 분류 | 기술 |
|------|------|
| 언어 | Python 3.10+ |
| 뉴스 수집 | feedparser, requests (WSJ RSS, CryptoCompare) |
| AI 분석 | Anthropic Claude API |
| 알림 | python-telegram-bot |
| 스케줄 | schedule |

---

## 📁 프로젝트 구조

```
news-curator/
├── main.py                  # 실행 진입점 (once / schedule 모드)
├── config.py                # API 키 및 설정 (⚠️ gitignore 처리)
├── scheduler.py             # 파이프라인 실행 및 스케줄 관리
├── analyzer.py              # Claude API 요약 + 감성 분석
├── bot.py                   # 텔레그램 메시지 포맷 및 발송
├── collectors/
│   ├── rss_collector.py     # WSJ RSS 뉴스 수집
│   └── crypto_collector.py  # CryptoCompare 크립토 뉴스 수집
└── requirements.txt
```

---

## ⚙️ 설치 및 실행

### 1. 패키지 설치
```bash
pip3 install feedparser requests anthropic python-telegram-bot schedule newsapi-python
```

### 2. config.py 설정
```python
# config.py
ANTHROPIC_API_KEY  = "your_claude_api_key"
TELEGRAM_BOT_TOKEN = "your_telegram_bot_token"
TELEGRAM_CHAT_ID   = "your_chat_id"
NEWSAPI_KEY        = "your_newsapi_key"

SCHEDULE_TIMES = ["07:00"]  # 발송 시간 설정
```

> ⚠️ `config.py` 는 `.gitignore` 에 추가하여 API 키가 GitHub에 노출되지 않도록 합니다.

### 3. 실행

**즉시 1회 실행**
```bash
python3 main.py --mode once
```

**스케줄 모드 (매일 자동 실행)**
```bash
python3 main.py --mode schedule
```

---

## 📱 텔레그램 출력 예시

```
📰 AI 뉴스 브리핑
2026/03/04 07:00
────────────────────

₿ 크립토
1. 🟢 Bitcoin surges past $90,000 amid...
   📝 비트코인이 기관 수요 증가로 9만 달러 돌파
   💡 단기 상승 모멘텀, 매수 관심 구간
   🔗 원문 보기

📈 주식/경제
2. 🔴 Fed signals rate hold amid inflation...
   📝 연준, 인플레이션 우려로 금리 동결 시사
   💡 위험자산 단기 조정 가능성
   🔗 원문 보기
────────────────────
Powered by Claude AI • Trading System
```

---

## 🗺 로드맵

- [x] 뉴스 자동 수집 (WSJ, CryptoCompare)
- [x] Claude AI 요약 + 감성 분석
- [x] 텔레그램 자동 발송
- [x] 스케줄러 (매일 오전 7시)
- [ ] RAG 기반 트레이딩 리서치봇 연동
- [ ] 뉴스 감성 점수를 트레이딩 전략 신호로 활용

---

## 🔗 관련 프로젝트

> 자율 트레이딩 시스템 포트폴리오의 일부입니다.

| 프로젝트 | 상태 |
|---------|------|
| P1 자동매매 시스템 | ✅ 완료 |
| P2 자동 기록 시스템 | ✅ 완료 |
| P3 자동 데이터 분석 | ✅ 완료 |
| P4 전략 자동 최적화 | 🔄 진행 중 |
| P5 리스크 관리 & 경보 | 📋 계획 |
| **뉴스 큐레이션 봇** | ✅ 완료 |
| RAG 트레이딩 리서치봇 | 📋 계획 |
