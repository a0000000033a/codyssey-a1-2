import argparse
import sys
from datetime import datetime

from cache_manager import get_cache, save_cache, save_report
from llm_client import generate_travel_report, get_travel_recommendation
from map_client import search_restaurants
from report_generator import build_report


def validate_date(date_text: str) -> str:
    """Validate that the provided date matches YYYY-MM-DD."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return date_text
    except ValueError:
        raise argparse.ArgumentTypeError("날짜 형식은 YYYY-MM-DD이어야 합니다.")


def main() -> None:
    parser = argparse.ArgumentParser(description="국내 여행 추천 CLI 프로그램")
    parser.add_argument("--date", required=True, type=validate_date, help="YYYY-MM-DD 형식의 여행 날짜")
    args = parser.parse_args()
    date = args.date

    errors = []
    print("[1/5] 캐시 확인 중...")
    cached = get_cache(date)
    if cached:
        recommendation = cached.get("recommendation", {})
        restaurants = cached.get("restaurants", [])
        errors = cached.get("errors", [])
        print("  - 캐시된 결과를 발견했습니다. API 호출을 건너뜁니다.")
    else:
        print("[2/5] LLM API로 여행지 추천 중...")
        try:
            recommendation = get_travel_recommendation(date)
        except Exception as exc:
            error_msg = f"여행 추천 생성 중 오류: {exc}"
            errors.append(error_msg)
            recommendation = {
                "recommended_city": "정보 없음",
                "weather": "정보 없음",
                "events": [],
                "reason": "추천 정보를 생성할 수 없습니다.",
            }

        print("[3/5] 지도 API로 맛집 검색 중...")
        try:
            restaurants = search_restaurants(recommendation.get("recommended_city", ""))
        except Exception as exc:
            error_msg = f"맛집 검색 중 오류: {exc}"
            errors.append(error_msg)
            restaurants = []

        print("[4/5] 최종 리포트 생성 중...")
        try:
            report = generate_travel_report(recommendation, restaurants)
        except Exception as exc:
            error_msg = f"리포트 생성 중 오류: {exc}"
            errors.append(error_msg)
            report = build_report(recommendation, restaurants)

        result_data = {
            "recommendation": recommendation,
            "restaurants": restaurants,
            "errors": errors,
        }
        save_cache(date, result_data)
        save_report(date, report)

        print("[5/5] 결과 저장 완료!")
        print(f"  - 데이터: results/{date}_data.json")
        print(f"  - 리포트: results/{date}_report.md")
        return

    print("[4/5] 최종 리포트 생성 중...")
    report = build_report(recommendation, restaurants)
    save_report(date, report)

    print("[5/5] 결과 저장 완료!")
    print(f"  - 데이터: results/{date}_data.json")
    print(f"  - 리포트: results/{date}_report.md")


if __name__ == "__main__":
    try:
        main()
    except argparse.ArgumentTypeError as exc:
        print(exc)
        sys.exit(1)
