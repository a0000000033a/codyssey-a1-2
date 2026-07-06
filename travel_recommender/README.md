# 국내 여행 추천 프로그램

이 프로그램은 사용자가 입력한 날짜를 기반으로 국내 여행지를 추천하고, Kakao Local API로 맛집을 검색하여 최종 여행 리포트를 생성하는 Python CLI 애플리케이션입니다.

## 실행 방법

1. 패키지 설치

```bash
pip install -r requirements.txt
```

2. 프로그램 실행 예시

```bash
python main.py --date "2025-08-15"
```

## API 키 설정 방법

### .env 파일 생성

프로젝트 루트 `travel_recommender` 폴더에 `.env` 파일을 생성하고 `.env.example` 파일 내용을 참고하여 API 키를 추가합니다.

```bash
cp .env.example .env
```

`.env` 파일 예시:

```text
OPENAI_API_KEY=your_openai_api_key_here
KAKAO_API_KEY=your_kakao_api_key_here
```

### 환경변수 직접 설정 방법

macOS/Linux:

```bash
export OPENAI_API_KEY="your_openai_api_key"
export KAKAO_API_KEY="your_kakao_api_key"
```

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY = "your_openai_api_key"
$env:KAKAO_API_KEY = "your_kakao_api_key"
```

## 결과물 확인 방법

실행 후 `results/` 폴더가 생성되며, 아래 파일이 저장됩니다.

- `results/{date}_data.json`: 추천 결과와 맛집 목록, 오류 메시지를 포함한 JSON 데이터
- `results/{date}_report.md`: 최종 여행 리포트 Markdown 파일

## 캐싱 동작 설명

같은 날짜로 실행할 때 `results/{date}_data.json` 파일이 이미 존재하면 LLM 및 지도 API 호출을 생략하고 캐시된 데이터를 재사용합니다.

## ⚠️ 보안 주의사항

- API 키를 코드, README, 결과물에 절대 포함하지 마세요.
- `.env` 파일을 git에 커밋하지 마세요.
- `.gitignore`에 `.env`가 포함되어 있는지 반드시 확인하세요.
