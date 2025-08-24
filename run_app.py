#!/usr/bin/env python3
"""
AI 로보어드바이저 실행 스크립트
"""

import os
import sys
import subprocess
import webbrowser
import time

def check_dependencies():
    """필요한 패키지 설치 확인"""
    print("🔍 필요한 패키지 설치 확인 중...")
    
    try:
        import streamlit
        import openai
        import langchain
        import chromadb
        print("✅ 모든 패키지가 설치되어 있습니다!")
        return True
    except ImportError as e:
        print(f"❌ 필요한 패키지가 설치되지 않았습니다: {e}")
        print("📦 requirements.txt를 설치해주세요:")
        print("   pip install -r requirements.txt")
        return False

def install_dependencies():
    """필요한 패키지 설치"""
    print("📦 필요한 패키지 설치 중...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ 패키지 설치가 완료되었습니다!")
        return True
    except subprocess.CalledProcessError:
        print("❌ 패키지 설치에 실패했습니다.")
        return False

def create_env_file():
    """환경 변수 파일 생성"""
    env_file = ".env"
    
    if not os.path.exists(env_file):
        print("🔧 .env 파일을 생성합니다...")
        
        with open(env_file, "w", encoding="utf-8") as f:
            f.write("# OpenAI API 설정\n")
            f.write("OPENAI_API_KEY=your_api_key_here\n\n")
            f.write("# 기타 설정\n")
            f.write("DEBUG=True\n")
        
        print("✅ .env 파일이 생성되었습니다.")
        print("⚠️  OpenAI API 키를 .env 파일에 설정해주세요!")
    else:
        print("✅ .env 파일이 이미 존재합니다.")

def run_streamlit():
    """Streamlit 앱 실행"""
    print("🚀 AI 로보어드바이저를 시작합니다...")
    
    # Streamlit 앱 실행
    try:
        # 새 터미널에서 Streamlit 실행
        if sys.platform == "win32":
            # Windows
            subprocess.Popen(["start", "cmd", "/k", "streamlit", "run", "frontend/app.py"], shell=True)
        elif sys.platform == "darwin":
            # macOS
            subprocess.Popen(["open", "-a", "Terminal", "streamlit", "run", "frontend/app.py"])
        else:
            # Linux
            subprocess.Popen(["gnome-terminal", "--", "streamlit", "run", "frontend/app.py"])
        
        print("✅ Streamlit 앱이 백그라운드에서 실행되고 있습니다.")
        print("🌐 브라우저가 자동으로 열립니다...")
        
        # 잠시 대기 후 브라우저 열기
        time.sleep(3)
        webbrowser.open("http://localhost:8501")
        
    except Exception as e:
        print(f"❌ Streamlit 실행 중 오류가 발생했습니다: {e}")
        print("💡 수동으로 실행하려면 다음 명령어를 사용하세요:")
        print("   streamlit run frontend/app.py")

def main():
    """메인 함수"""
    print("=" * 50)
    print("🤖 AI 로보어드바이저 - 투자 성향 진단 & 포트폴리오 추천")
    print("=" * 50)
    
    # 1. 의존성 확인
    if not check_dependencies():
        print("\n📦 의존성 설치를 진행하시겠습니까? (y/n)")
        choice = input().lower()
        
        if choice == 'y':
            if not install_dependencies():
                return
        else:
            print("❌ 필요한 패키지가 설치되지 않아 앱을 실행할 수 없습니다.")
            return
    
    # 2. 환경 변수 파일 생성
    create_env_file()
    
    # 3. Streamlit 앱 실행
    run_streamlit()
    
    print("\n" + "=" * 50)
    print("🎉 AI 로보어드바이저가 성공적으로 시작되었습니다!")
    print("=" * 50)
    print("\n📱 사용 방법:")
    print("1. 브라우저에서 http://localhost:8501 접속")
    print("2. 사이드바에서 OpenAI API 키 입력")
    print("3. 투자 성향 진단 시작")
    print("\n💡 문제가 발생하면 다음을 확인하세요:")
    print("   - OpenAI API 키가 올바르게 설정되었는지")
    print("   - 모든 패키지가 설치되었는지")
    print("   - 방화벽이 8501 포트를 차단하지 않는지")

if __name__ == "__main__":
    main()
