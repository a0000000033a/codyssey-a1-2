import os
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")
KAKAO_API_KEY = os.getenv("KAKAO_API_KEY")

if not KAKAO_API_KEY:
    raise SystemExit(
        "KAKAO_API_KEY가 설정되어 있지 않습니다. .env 파일에 KAKAO_API_KEY를 추가하거나 환경변수로 설정해주세요."
    )


def search_restaurants(city: str, count: int = 5) -> list:
    """Search Kakao Local for restaurants in the given city and return normalized results."""
    keyword = f"{city} 맛집"
    url = "https://dapi.kakao.com/v2/local/search/keyword.json"
    headers = {"Authorization": f"KakaoAK {KAKAO_API_KEY}"}
    params = {"query": keyword, "size": count}

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        documents = data.get("documents", [])

        restaurants = []
        for item in documents[:count]:
            restaurants.append({
                "name": item.get("place_name", ""),
                "address": item.get("address_name", ""),
                "category": item.get("category_name", ""),
                "url": item.get("place_url", ""),
                "x": float(item.get("x", 0)) if item.get("x") else 0,
                "y": float(item.get("y", 0)) if item.get("y") else 0,
            })

        return restaurants
    except requests.exceptions.RequestException as exc:
        print(f"지도 API 오류 발생: {exc}")
        return []
    except ValueError as exc:
        print(f"지도 API 응답 처리 중 오류 발생: {exc}")
        return []
