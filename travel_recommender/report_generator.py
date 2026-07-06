from typing import List


def format_restaurants(restaurants: List[dict]) -> str:
    """맛집 목록을 Markdown 형식으로 변환한다."""
    if not restaurants:
        return "데이터 없음"

    lines = []
    for item in restaurants:
        lines.append(
            f"- **{item.get('name', '이름 없음')}** | {item.get('category', '카테고리 없음')} | {item.get('address', '주소 없음')} | {item.get('url', 'URL 없음')}"
        )
    return "\n".join(lines)


def build_report(recommendation: dict, restaurants: List[dict]) -> str:
    """최종 여행 리포트를 Markdown 텍스트로 생성한다."""
    city = recommendation.get("recommended_city", "알 수 없음")
    weather = recommendation.get("weather", "정보 없음")
    events = recommendation.get("events", [])
    reason = recommendation.get("reason", "정보 없음")

    events_text = "\n".join(f"- {event}" for event in events) if events else "정보 없음"
    restaurant_text = format_restaurants(restaurants)

    report = (
        "# 국내 여행 추천 리포트\n\n"
        "## 추천 지역 및 요약\n"
        f"- 추천 지역: **{city}**\n"
        f"- 추천 이유: {reason}\n\n"
        "## 날씨 요약\n"
        f"{weather}\n\n"
        "## 행사/축제\n"
        f"{events_text}\n\n"
        "## 추천 맛집\n"
        f"{restaurant_text}\n\n"
        "## 1일 일정 제안\n"
        f"- 오전: {city}의 대표 관광지를 방문하여 지역 분위기를 즐깁니다.\n"
        f"- 오후: 현지 행사나 축제를 체험하고 카페나 맛집을 방문합니다.\n"
        f"- 저녁: 추천 맛집에서 식사를 하고 편안한 저녁 시간을 보냅니다.\n"
    )
    return report
