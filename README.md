# 🤖 AI 로보어드바이저 (AI Robo-Advisor)

> **증권회사 AI 해커톤을 위한 지능형 투자 포트폴리오 추천 시스템**

## 🎯 **프로젝트 개요**

AI 기술을 활용하여 개인의 투자 성향을 분석하고, 맞춤형 금융 포트폴리오를 추천하는 로보어드바이저입니다.

### **주요 기능**
- 🧠 **투자 성향 진단**: MBTI 스타일의 투자 성향 테스트
- 📊 **맞춤형 포트폴리오**: 개인 상황에 맞는 자산 배분 추천
- 🤖 **AI 상담**: RAG 시스템 기반 전문적인 투자 상담 서비스
- 📚 **금융 교육**: 다양한 금융 상품에 대한 설명

### **지원하는 상품**
- 주식, ETF, 펀드, 채권
- ISA, 적금, 예금
- 부동산, 원자재 등

## 🏗️ **기술 스택**

### **Backend**
- **Python 3.9+**: 메인 프로그래밍 언어
- **FastAPI**: 백엔드 API 프레임워크
- **LangChain**: RAG 시스템 오케스트레이션
- **ChromaDB**: 벡터 데이터베이스

### **Frontend**
- **Streamlit**: 웹 애플리케이션 UI
- **Plotly**: 데이터 시각화

### **AI/ML**
- **OpenAI GPT-4**: 대화형 AI 모델
- **OpenAI Embeddings**: 텍스트 벡터화

### **데이터 소스**
- **가상 실시간 데이터**: 24시간 시장 시뮬레이션
- **웹 스크래핑**: 네이버/다음 금융 실시간 시세
- **샘플 데이터**: 기본 금융 상품 정보

## 🚀 **빠른 시작**

### **1. 저장소 클론**
```bash
git clone https://github.com/baebae-dev/hackerton.git
cd hackerton
```

### **2. 가상환경 생성 및 활성화**
```bash
# 가상환경 생성
python -m venv paysec

# 가상환경 활성화
# Windows
paysec\Scripts\activate

# macOS/Linux
source paysec/bin/activate
```

### **3. 의존성 설치**
```bash
pip install -r requirements.txt
```

### **4. 환경 변수 설정**
```bash
# .env 파일 생성
cp .env.example .env

# OpenAI API 키 설정
# OPENAI_API_KEY=your_openai_api_key_here
```

### **5. 애플리케이션 실행**
```bash
streamlit run frontend/app.py
```

### **6. 브라우저에서 접속**
```
http://localhost:8501
```

## 📁 **프로젝트 구조**

```
hackerton/
├── frontend/                 # Streamlit 웹 애플리케이션
│   └── app.py              # 메인 애플리케이션
├── rag/                     # RAG 시스템
│   └── rag_system.py       # 핵심 RAG 로직
├── services/                # 비즈니스 로직
│   ├── investment_quiz.py  # 투자 성향 진단
│   ├── virtual_market_data.py  # 가상 시장 데이터
│   └── web_scraper.py      # 웹 스크래핑
├── models/                  # 데이터 모델
│   ├── user_profile.py     # 사용자 프로필
│   └── financial_products.py  # 금융 상품
├── data/                    # 데이터
│   └── sample_financial_data.py  # 샘플 데이터
├── requirements.txt         # Python 의존성
├── .env                     # 환경 변수
└── README.md               # 프로젝트 문서
```

## 🔧 **설치 가이드 (상세)**

### **Python 버전 확인**
```bash
python --version
# Python 3.9 이상 필요
```

### **가상환경 사용 이유**
- 프로젝트별 독립적인 패키지 관리
- 시스템 Python 환경과 분리
- 의존성 충돌 방지

### **가상환경 활성화 확인**
```bash
# 프롬프트 앞에 (paysec) 표시 확인
(paysec) C:\Users\username\hackerton>
```

### **패키지 설치 확인**
```bash
pip list
# 필요한 패키지들이 설치되어 있는지 확인
```

## 🌐 **데이터 소스 설정**

### **자동 활성화 (기본값)**
- ✅ **가상 실시간 데이터**: 24시간 시장 시뮬레이션
- ✅ **웹 스크래핑**: 네이버/다음 금융 실시간 시세
- ❌ **한국투자증권 API**: API 키 필요 (선택사항)

### **데이터 수집 과정**
1. **가상 데이터**: 즉시 생성 (24개 상품)
2. **웹 스크래핑**: 자동으로 실제 시세 수집
3. **RAG 시스템**: 두 데이터 소스 모두 활용

## 🤖 **RAG 시스템 작동 원리**

### **검색 + 생성 (Retrieval + Generation)**
1. **사용자 질문** → 벡터로 변환
2. **벡터 데이터베이스**에서 관련 정보 검색
3. **GPT-4**가 검색된 정보를 바탕으로 답변 생성

### **장점**
- 최신 정보 반영
- 관련 정보만 선별
- 맞춤형 답변 생성

## 🚨 **문제 해결**

### **가상환경 활성화 실패**
```bash
# Windows
paysec\Scripts\activate.bat

# macOS/Linux
source paysec/bin/activate
```

### **패키지 설치 오류**
```bash
# 가상환경이 활성화되어 있는지 확인
which python  # macOS/Linux
where python  # Windows

# pip 업그레이드
pip install --upgrade pip
```

### **Streamlit 실행 오류**
```bash
# 포트 충돌 시
streamlit run frontend/app.py --server.port 8502

# 또는
streamlit run frontend/app.py --server.address 0.0.0.0
```

## 📊 **해커톤 데모 시나리오**

### **1단계: 기본 기능 시연**
- 투자 성향 진단 퀴즈
- 맞춤형 포트폴리오 추천

### **2단계: 실시간 데이터 연동**
- 가상 시장 데이터 시연
- 웹 스크래핑 실제 시세 표시

### **3단계: AI 상담 하이라이트**
- RAG 시스템 활용
- 개인화된 투자 상담

## 🤝 **기여하기**

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 **라이선스**

이 프로젝트는 해커톤 데모용으로 제작되었습니다.

## 📞 **연락처**

- **프로젝트 링크**: [https://github.com/baebae-dev/hackerton](https://github.com/baebae-dev/hackerton)

---

⭐ **이 프로젝트가 도움이 되었다면 스타를 눌러주세요!**
