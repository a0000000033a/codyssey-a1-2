import json
import os
import sys
from pathlib import Path

import openai
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    sys.exit(
        "OPENAI_API_KEY가 설정되어 있지 않습니다. .env 파일에 OPENAI_API_KEY를 추가하거나 환경변수로 설정해주세요."
    )

client = openai.OpenAI(api_key=OPENAI_API_KEY)
MODEL_NAME = "gpt-3.5-turbo"


def _request_openai(prompt: str) -> str:
    """OpenAI API 호출을 수행하고 텍스트 응답을 반환한다."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


def get_travel_recommendation(date: str) -> dict:
    """LLM에 여행 추천을 요청하고 JSON 결과를 반환한다."""
    base_prompt = (
        f"{date}에 국내 여행하기 좋은 도시를 월과 계절 기준으로 추천해줘. "
        "반드시 아래 JSON 형식만 응답해줘.\n"
        "{\n"
        "  \"recommended_city\": \"string\",\n"
        "  \"weather\": \"string\",\n"
        "  \"events\": [\"string\", ...],\n"
        "  \"reason\": \"string\"\n"
        "}\n"
    )

    retry_prompt = (
        "이전 응답이 JSON 형식이 아니면, 아래 정확한 스키마만으로 다시 응답해줘.\n"
        "{\n"
        "  \"recommended_city\": \"string\",\n"
        "  \"weather\": \"string\",\n"
        "  \"events\": [\"string\", ...],\n"
        "  \"reason\": \"string\"\n"
        "}\n"
    )

    for attempt in range(2):
        try:
            prompt = base_prompt if attempt == 0 else retry_prompt
            raw_text = _request_openai(prompt)
            result = json.loads(raw_text)
            if not all(key in result for key in ["recommended_city", "weather", "events", "reason"]):
                raise ValueError("필수 필드가 누락되었습니다.")
            return result
        except (json.JSONDecodeError, ValueError) as err:
            if attempt == 1:
                raise RuntimeError(f"LLM 여행 추천 JSON 파싱 실패: {err}") from err
        except Exception as err:
            raise RuntimeError(f"LLM API 호출 중 오류 발생: {err}") from err


def generate_travel_report(recommendation: dict, restaurants: list) -> str:
    """LLM에 최종 여행 리포트 생성을 요청하고 Markdown 텍스트를 반환한다."""
    try:
        city = recommendation.get("recommended_city", "알 수 없음")
        weather = recommendation.get("weather", "정보 없음")
        events = recommendation.get("events", [])
        reason = recommendation.get("reason", "정보 없음")

        restaurants_section = "데이터 없음"
        if restaurants:
            lines = [f"- {item['name']} | {item['category']} | {item['address']} | {item['url']}" for item in restaurants]
            restaurants_section = "\n".join(lines)

        report = (
            f"# 여행 추천 리포트\n\n"
            f"## 추천 지역\n"
            f"**{city}**\n\n"
            f"### 추천 이유\n"
            f"{reason}\n\n"
            f"## 날씨 요약\n"
            f"{weather}\n\n"
            f"## 행사/축제\n"
            f"{chr(10).join(f'- {event}' for event in events) if events else '정보 없음'}\n\n"
            f"## 추천 맛집\n"
            f"{restaurants_section}\n\n"
            f"## 1일 일정 제안\n"
            f"- 오전: {city}의 대표 관광지를 방문하고 현지 분위기를 느껴보세요.\n"
            f"- 오후: 지역 행사를 즐기거나 근처 카페/맛집을 방문해보세요.\n"
            f"- 저녁: 추천 맛집에서 식사하고 야경을 감상하세요.\n"
        )

        return report
    except Exception as err:
        raise RuntimeError(f"LLM 리포트 생성 중 오류 발생: {err}") from err
