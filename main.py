# main.py

import argparse
from scheduler import run_pipeline, start_scheduler

def main():
    parser = argparse.ArgumentParser(description="AI 뉴스 큐레이션 봇")
    parser.add_argument(
        "--mode",
        choices=["once", "schedule"],
        default="once",
        help="once: 즉시 1회 실행 / schedule: 스케줄 모드"
    )
    args = parser.parse_args()

    if args.mode == "once":
        print("🚀 즉시 실행 모드")
        run_pipeline()
    else:
        print("⏰ 스케줄 모드")
        start_scheduler()

if __name__ == "__main__":
    main()

