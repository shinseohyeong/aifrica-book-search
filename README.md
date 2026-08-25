# Aifrica Book Search API

CSV 도서 데이터를 SQLite 데이터베이스에 저장하고, FastAPI로 도서명 검색과 페이지네이션을 제공하는 간단한 도서 검색 API입니다.

## 주요 기능

- 도서명(`title`) 기준 키워드 검색
- 페이지 번호와 페이지당 결과 수를 이용한 페이지네이션
- CSV 파일 기반 초기 데이터 적재
- FastAPI 자동 문서 제공

## 기술 스택

- Python 3.12+
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pandas
- Pydantic

## 프로젝트 구조

```text
.
├── app/
│   ├── database.py       # SQLite 엔진과 세션 설정
│   ├── main.py           # FastAPI 앱 진입점
│   ├── models.py         # SQLAlchemy Book 모델
│   ├── schema.py         # API 응답 스키마
│   └── routers/
│       └── books.py      # 도서 검색 API
├── data/
│   └── books.csv         # 초기 도서 데이터
├── scripts/
│   └── init_db.py        # 테이블 생성 및 CSV 적재
├── requirements.txt
└── books.db              # 초기화 후 생성되는 SQLite 파일
```

## 설치

PowerShell에서 프로젝트 루트로 이동한 뒤 가상환경을 생성하고 활성화합니다.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

의존성을 설치합니다.

```powershell
pip install -r requirements.txt
```

`requirements.txt` 설치가 Python 버전이나 패키지 버전 문제로 실패하면, 아래 핵심 패키지를 먼저 설치할 수 있습니다.

```powershell
pip install fastapi uvicorn sqlalchemy pandas
```

## 데이터베이스 초기화

프로젝트 루트에서 다음 명령을 실행합니다.

```powershell
python -m scripts.init_db
```

이 명령은 `books.db`를 만들고 `data/books.csv`의 데이터를 `books` 테이블에 적재합니다. 이미 데이터가 있으면 중복 적재하지 않습니다.

## 서버 실행

```powershell
python -m uvicorn app.main:app --reload
```

기본 주소는 [http://127.0.0.1:8000](http://127.0.0.1:8000)입니다.

## API 사용법

### 상태 확인

```http
GET /
```

응답:

```json
{
	"message": "book search api"
}
```

### 도서 검색

```http
GET /books?keyword={도서명}&page={페이지번호}&size={페이지당결과수}
```

모든 파라미터는 선택 사항입니다.

- `keyword`: 도서명 검색어
- `page`: 페이지 번호, 기본값 `1`
- `size`: 페이지당 결과 수, 기본값 `10`, 최대 `100`

예시:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/books?keyword=마지막%20편지&page=1&size=10"
```

응답 형식:

```json
{
	"items": [
		{
			"id": 1,
			"title": "도서 제목",
			"author": "저자",
			"publisher": "출판사",
			"category": "카테고리",
			"published_date": "2020-02-03",
			"isbn": 9785197339849,
			"price": 18000,
			"stock": 45
		}
	],
	"page": 1,
	"size": 10,
	"total": 1,
	"total_page": 1
}
```

## API 문서

서버 실행 후 다음 주소에서 자동 생성된 문서를 확인할 수 있습니다.

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 주의사항

- 데이터베이스 초기화 명령은 반드시 프로젝트 루트에서 실행합니다.
- `scripts/init_db.py`를 파일 경로로 직접 실행하기보다 `python -m scripts.init_db` 방식으로 실행해야 `app` 모듈을 정상적으로 찾을 수 있습니다.
- ISBN은 현재 데이터베이스 모델과 API 스키마에서 정수로 관리됩니다.
