# 🚀 AI 로보어드바이저 설정 및 실행 가이드

## 📋 목차
1. [프로젝트 개요](#프로젝트-개요)
2. [사전 요구사항](#사전-요구사항)
3. [설치 및 설정](#설치-및-설정)
4. [실행 방법](#실행-방법)
5. [사용 방법](#사용-방법)
6. [문제 해결](#문제-해결)
7. [개발 및 확장](#개발-및-확장)

## 🎯 프로젝트 개요

**AI 로보어드바이저**는 증권회사 직원들을 위한 AI 기반 투자 상담 시스템입니다.

### 주요 기능
- 🧠 **투자 성향 진단**: MBTI 스타일의 투자 성향 테스트
- 📊 **맞춤형 포트폴리오**: 개인 상황에 맞는 자산 배분 추천
- 🤖 **AI 상담**: RAG 기반 전문적인 투자 상담
- 📚 **금융 교육**: 다양한 금융 상품에 대한 설명

### 기술 스택
- **Backend**: Python, FastAPI
- **Frontend**: Streamlit
- **AI**: OpenAI GPT-4, LangChain
- **Vector DB**: ChromaDB
- **Data**: 금융 상품 정보, 투자 지식 베이스

## 🔧 사전 요구사항

### 필수 소프트웨어
- **Python 3.8+** (3.9 이상 권장)
- **pip** (Python 패키지 관리자)
- **Git** (버전 관리)

### API 키
- **OpenAI API Key** (GPT-4 사용을 위해 필요)
  - [OpenAI Platform](https://platform.openai.com/)에서 발급
  - 유료 서비스 (사용량에 따라 과금)

### 시스템 요구사항
- **RAM**: 최소 4GB (8GB 권장)
- **저장공간**: 최소 2GB
- **인터넷**: OpenAI API 접근을 위한 안정적인 연결

## 📦 설치 및 설정

### 1단계: 프로젝트 클론
```bash
git clone <repository-url>
cd hackerton
```

### 2단계: 가상환경 생성 (권장)
```bash
# Python 가상환경 생성
python -m venv venv

# 가상환경 활성화
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3단계: 의존성 설치
```bash
pip install -r requirements.txt
```

### 4단계: 환경 변수 설정
```bash
# .env 파일 생성
cp .env.example .env

# OpenAI API 키 설정
# .env 파일을 열어서 OPENAI_API_KEY 값을 설정
OPENAI_API_KEY=your_actual_api_key_here
```

## 🚀 실행 방법

### 방법 1: 자동 실행 스크립트 (권장)
```bash
python run_app.py
```

### 방법 2: 수동 실행
```bash
# Streamlit 앱 실행
streamlit run frontend/app.py

# 또는 FastAPI 백엔드 실행 (별도 터미널)
uvicorn backend.main:app --reload
```

### 방법 3: Docker 실행 (선택사항)
```bash
# Docker 이미지 빌드
docker build -t ai-robo-advisor .

# 컨테이너 실행
docker run -p 8501:8501 ai-robo-advisor
```

## 📱 사용 방법

### 1단계: 앱 접속
- 브라우저에서 `http://localhost:8501` 접속
- 사이드바에서 OpenAI API 키 입력

### 2단계: 기본 정보 입력
- 나이대 선택
- 보유 자산 규모 선택

### 3단계: 투자 성향 진단
- 8개 질문에 답변
- 투자 성향 분석 결과 확인

### 4단계: AI 상담
- 맞춤형 포트폴리오 추천 받기
- 추가 질문하기
- 금융 상품 정보 조회

## 🔍 문제 해결

### 일반적인 문제들

#### 1. 패키지 설치 오류
```bash
# pip 업그레이드
pip install --upgrade pip

# 캐시 클리어
pip cache purge

# 개별 패키지 설치
pip install streamlit openai langchain chromadb
```

#### 2. OpenAI API 오류
- API 키가 올바르게 설정되었는지 확인
- API 키에 충분한 크레딧이 있는지 확인
- API 사용량 한도 확인

#### 3. 포트 충돌
```bash
# 다른 포트로 실행
streamlit run frontend/app.py --server.port 8502
```

#### 4. 메모리 부족
- 다른 애플리케이션 종료
- 가상환경 재시작
- 시스템 재부팅

### 로그 확인
```bash
# Streamlit 로그
streamlit run frontend/app.py --logger.level debug

# Python 로그
python -u run_app.py
```

## 🛠️ 개발 및 확장

### 프로젝트 구조
```
hackerton/
├── backend/           # FastAPI 백엔드
├── frontend/          # Streamlit 프론트엔드
├── data/              # 금융 데이터
├── rag/               # RAG 시스템
├── models/            # 데이터 모델
├── services/          # 비즈니스 로직
└── notebooks/         # 데이터 분석
```

### 새로운 기능 추가

#### 1. 새로운 금융 상품 추가
```python
# data/sample_financial_data.py에 상품 정보 추가
{
    "product_id": "NEW_PRODUCT_001",
    "name": "새로운 상품",
    "product_type": ProductType.STOCK,
    # ... 기타 정보
}
```

#### 2. 새로운 진단 질문 추가
```python
# services/investment_quiz.py에 질문 추가
{
    "id": 9,
    "category": "new_category",
    "question": "새로운 질문",
    "options": [...]
}
```

#### 3. RAG 시스템 확장
```python
# rag/rag_system.py에 새로운 메서드 추가
def get_custom_analysis(self, user_profile):
    # 커스텀 분석 로직
    pass
```

### 데이터베이스 연동
```python
# PostgreSQL, MySQL 등 외부 DB 연동
# models/database.py에 연결 설정 추가
```

### API 확장
```python
# backend/api/에 새로운 엔드포인트 추가
@router.post("/custom-endpoint")
async def custom_endpoint():
    # 커스텀 로직
    pass
```

## 📚 추가 리소스

### 문서
- [Streamlit 공식 문서](https://docs.streamlit.io/)
- [FastAPI 공식 문서](https://fastapi.tiangolo.com/)
- [LangChain 문서](https://python.langchain.com/)
- [OpenAI API 문서](https://platform.openai.com/docs/)

### 학습 자료
- [Python 기초](https://docs.python.org/3/tutorial/)
- [금융 투자 기초](https://www.fsc.go.kr/)
- [AI/ML 기초](https://www.coursera.org/learn/machine-learning)

### 커뮤니티
- [GitHub Issues](https://github.com/your-repo/issues)
- [Stack Overflow](https://stackoverflow.com/)
- [Python 한국 사용자 그룹](https://www.facebook.com/groups/pythonkorea/)

## 🤝 기여하기

### 버그 리포트
- GitHub Issues에 상세한 설명과 함께 등록
- 재현 가능한 단계 포함
- 시스템 정보 및 로그 첨부

### 기능 제안
- 새로운 아이디어나 개선사항 제안
- 사용자 스토리와 함께 설명
- 구현 우선순위 제안

### 코드 기여
- Fork 후 Pull Request 생성
- 코드 스타일 가이드 준수
- 테스트 코드 포함

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 📞 문의

프로젝트에 대한 문의사항이 있으시면:
- GitHub Issues 등록
- 이메일: your-email@example.com
- 팀 내부 채널 활용

---

**🎉 AI 로보어드바이저와 함께 스마트한 투자를 시작하세요!**
