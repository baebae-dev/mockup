import os
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

# OpenAI API 설정
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 기타 설정
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
ENVIRONMENT = os.getenv("ENVIRONMENT", "hackathon_demo")

# Streamlit 설정
STREAMLIT_SERVER_PORT = int(os.getenv("STREAMLIT_SERVER_PORT", "8501"))
STREAMLIT_SERVER_ADDRESS = os.getenv("STREAMLIT_SERVER_ADDRESS", "localhost")

# RAG 시스템 설정
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))
SIMILARITY_SEARCH_K = int(os.getenv("SIMILARITY_SEARCH_K", "5"))

# 한국투자증권 API 설정
KIS_API_KEY = os.getenv("KIS_API_KEY", "")
KIS_API_SECRET = os.getenv("KIS_API_SECRET", "")
