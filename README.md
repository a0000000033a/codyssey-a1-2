# 국내 여행 추천 프로그램

## 프로그램 개요

이 프로그램은 사용자가 여행 날짜를 입력하면 LLM이 국내 여행지를 추천하고, 추천 도시의 맛집을 Kakao Local API로 검색하여 최종 여행 리포트(Markdown)를 자동 생성합니다. 생성된 결과는 `results/` 폴더에 JSON과 `.md` 파일로 저장되어 나중에 다시 확인할 수 있습니다. Python 3.10 이상에서 CLI 방식으로 실행되며, OpenAI의 LLM과 Kakao Local API를 함께 활용합니다.

## 프로젝트 구조

```
travel_recommender/
├── main.py              
├── llm_client.py        
├── map_client.py        
├── report_generator.py  
├── cache_manager.py     
├── .env.example         
├── .gitignore           
├── requirements.txt     
└── README.md            
```

- `main.py` : CLI 진입점으로 날짜 입력, 캐시 확인, API 호출, 결과 저장 흐름을 제어합니다.
- `llm_client.py` : OpenAI API를 호출하여 여행 추천 JSON과 최종 리포트 생성을 담당합니다.
- `map_client.py` : Kakao Local API를 사용해 추천 도시의 맛집을 검색합니다.
- `report_generator.py` : 추천 결과와 맛집 정보를 바탕으로 Markdown 리포트를 생성합니다.
- `cache_manager.py` : `results/` 폴더에 JSON 캐시를 저장하고 불러오는 기능을 제공합니다.
- `.env.example` : 실제 API 키 없이 `.env` 파일 생성 시 참고할 예시 내용을 담고 있습니다.
- `.gitignore` : `.env`, `results/`, `__pycache__/`, `*.pyc`, `.DS_Store` 등을 제외하도록 설정합니다.
- `requirements.txt` : 필요한 Python 패키지 목록을 정의합니다.
- `README.md` : 이 문서입니다.

## 사전 준비 (API 키 발급)

### OpenAI API 키
- 발급 URL: https://platform.openai.com/api-keys
- 발급 절차:
  1. OpenAI 계정에 로그인합니다.
  2. `API keys` 메뉴로 이동합니다.
  3. 새 키를 생성합니다.
  4. 생성된 키를 복사하여 `.env` 파일 또는 환경변수에 저장합니다.

### Kakao Local API 키
- 발급 URL: https://developers.kakao.com
- 발급 절차:
  1. Kakao Developers에 로그인합니다.
  2. 애플리케이션을 생성하거나 기존 앱을 선택합니다.
  3. `앱 키` 메뉴로 이동합니다.
  4. REST API 키를 확인하여 복사합니다.
  5. 해당 키를 `.env` 파일 또는 환경변수에 저장합니다.
- 이 프로그램은 Kakao Local API의 **REST API 키**를 사용합니다.

## 설치 방법

1. 저장소 클론

```bash
git clone <repository-url>
cd travel_recommender
```

2. 패키지 설치

```bash
pip install -r requirements.txt
```

3. .env 파일 생성 (.env.example을 복사해서 만들기)

```bash
# macOS/Linux
cp .env.example .env

# Windows PowerShell
copy .env.example .env
```

4. .env 파일에 실제 API 키 입력 (편집기로 열어서 수정)

```text
OPENAI_API_KEY=여기에_실제_키_입력
KAKAO_API_KEY=여기에_실제_키_입력
```

## API 키 환경변수 설정 방법

### macOS / Linux (현재 터미널 세션에만 적용)

```bash
export OPENAI_API_KEY="your_openai_api_key"
export KAKAO_API_KEY="your_kakao_api_key"
```

### Windows PowerShell (현재 세션에만 적용)

```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
$env:KAKAO_API_KEY="your_kakao_api_key"
```

### Windows 명령 프롬프트(cmd)

```cmd
set OPENAI_API_KEY=your_openai_api_key
set KAKAO_API_KEY=your_kakao_api_key
```

- 이 세션 방식은 터미널을 닫으면 초기화됩니다.
- 영구 설정이 필요하면 `.env` 파일 방식을 권장합니다.

## 실행 방법

### 기본 실행

```bash
python main.py --date "YYYY-MM-DD"
``` 

### 실행 예시

```bash
python main.py --date "2025-08-15"
```

### 잘못된 날짜 형식 입력 시

```bash
python main.py --date "2025/08/15"
# 출력: 날짜 형식 오류 안내 + 사용법 출력 후 종료
```

### 실행 중 출력되는 진행 로그 예시

```text
[1/5] 캐시 확인 중...
[2/5] LLM API로 여행지 추천 중...
[3/5] 지도 API로 맛집 검색 중...
[4/5] 최종 리포트 생성 중...
[5/5] 결과 저장 완료!
  - 데이터: results/2025-08-15_data.json
  - 리포트: results/2025-08-15_report.md
```

## 결과물 확인 방법

### results/ 폴더 구조 설명

```
results/
├── 2025-08-15_data.json    # 원본 데이터 (추천 결과 + 맛집 + 오류 목록)
└── 2025-08-15_report.md    # 최종 여행 리포트
```

### JSON 파일 구조 예시

```json
{
  "recommendation": {
    "recommended_city": "제주",
    "weather": "맑고 따뜻한 날씨",
    "events": ["제주 해비치 아트 페스티벌"],
    "reason": "8월은 제주의 성수기로..."
  },
  "restaurants": [
    {
      "name": "흑돼지 맛집",
      "address": "제주시 ...",
      "category": "음식점 > 한식",
      "url": "http://place.map.kakao.com/...",
      "x": 126.123,
      "y": 33.456
    }
  ],
  "errors": []
}
```

### Markdown 리포트 포함 항목 설명

- 추천 지역 및 추천 이유
- 날씨 요약
- 행사/축제 목록
- 맛집 리스트 (0건이면 "데이터 없음" 표기)
- 1일 여행 일정 제안 (오전/오후/저녁)

## 캐싱 동작 안내

- 같은 `--date`로 재실행하면 외부 API 호출 없이 저장된 JSON을 재사용합니다.
- 캐시를 초기화하려면 `results/` 폴더에서 해당 날짜 파일을 삭제하면 됩니다.
- 이 기능은 외부 API 비용을 절감하고 실행 속도를 높이기 위해 설계되었습니다.

## 오류 대응 방법

| 오류 상황 | 원인 | 대응 방법 |
|-----------|------|-----------|
| API 키 미설정 오류 | .env 파일 없음 또는 키 값 누락 | .env 파일 생성 후 키 입력 |
| OpenAI 인증 오류 (401) | API 키 오류 또는 만료 | OpenAI 대시보드에서 키 확인 |
| Kakao API 인증 오류 (401/403) | REST API 키 오류 또는 앱 설정 문제 | Kakao Developers에서 키/도메인 설정 확인 |
| LLM JSON 파싱 실패 | LLM 응답 형식 오류 | 자동으로 1회 재시도, 실패 시 errors에 기록 |
| 맛집 검색 결과 0건 | 검색 키워드 또는 API 문제 | 리포트에 "데이터 없음"으로 표기 후 계속 진행 |
| 네트워크 오류 | 인터넷 연결 문제 | 연결 확인 후 재실행 |

## ⚠️ 보안 주의사항

### 절대 하지 말아야 할 것

- ❌ API 키를 코드(.py 파일)에 직접 작성하지 않는다
- ❌ .env 파일을 git에 커밋하지 않는다
- ❌ README.md나 결과 파일(JSON/Markdown)에 실제 키를 포함하지 않는다
- ❌ API 키를 슬랙, 이메일, 메신저로 공유하지 않는다

### 반드시 해야 할 것

- ✅ .gitignore에 .env가 포함되어 있는지 확인한다
- ✅ API 키는 .env 파일 또는 환경변수로만 관리한다
- ✅ 키가 유출되었다면 즉시 해당 서비스에서 키를 재발급한다

### 왜 이게 중요한가?

1. 협업/공유 시 실수로 키가 공개되는 것을 막는다
2. 키를 교체해도 코드를 수정하지 않아도 된다 (운영/배포에 유리)
3. 과금/쿼터가 걸린 서비스에서 예상치 못한 비용 사고를 예방한다
