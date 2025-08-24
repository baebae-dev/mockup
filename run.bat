@echo off
chcp 65001 >nul

echo 🚀 AI 로보어드바이저 실행 스크립트
echo ==================================

REM Python 버전 확인
echo 📋 Python 버전 확인 중...
python --version

REM 가상환경 생성 (없는 경우)
if not exist "paysec" (
    echo 🔧 가상환경 'paysec' 생성 중...
    python -m venv paysec
)

REM 가상환경 활성화
echo 🔧 가상환경 활성화 중...
call paysec\Scripts\activate.bat

REM pip 업그레이드
echo 📦 pip 업그레이드 중...
python -m pip install --upgrade pip

REM 의존성 설치
echo 📦 필요한 패키지 설치 중...
pip install -r requirements.txt

REM 환경 변수 파일 확인
if not exist ".env" (
    echo ⚠️  .env 파일이 없습니다. env.example을 복사합니다...
    copy env.example .env
    echo 💡 .env 파일을 열어서 OpenAI API 키를 설정하세요!
)

REM Streamlit 실행
echo 🌐 Streamlit 애플리케이션 시작 중...
echo 📍 브라우저에서 http://localhost:8501 접속하세요
echo 🛑 종료하려면 Ctrl+C를 누르세요
echo.

streamlit run frontend/app.py

pause
