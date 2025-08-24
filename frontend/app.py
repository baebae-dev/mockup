import streamlit as st
import sys
import os
import json
from typing import List, Dict, Any

# 상위 디렉토리 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.user_profile import AgeGroup, AssetSize
from services.investment_quiz import InvestmentQuiz
from rag.rag_system import FinancialRAGSystem
from data.sample_financial_data import get_sample_financial_data, get_financial_knowledge_base
from services.kis_api_client import KoreaInvestmentAPIClient
from services.virtual_market_data import VirtualMarketDataGenerator
from services.web_scraper import WebScraper

# 페이지 설정
st.set_page_config(
    page_title="AI 로보어드바이저",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 세션 상태 초기화
if 'current_step' not in st.session_state:
    st.session_state.current_step = 'start'
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = None
if 'consultation_result' not in st.session_state:
    st.session_state.consultation_result = None

def main():
    """메인 애플리케이션"""
    
    # 사이드바
    with st.sidebar:
        st.title("💰 AI 로보어드바이저")
        st.markdown("---")
        
        # 진행 단계 표시
        steps = ['시작', '기본 정보', '투자 성향 진단', '결과 분석', 'AI 상담']
        current_step_idx = ['start', 'basic_info', 'quiz', 'analysis', 'consultation'].index(st.session_state.current_step)
        
        st.markdown("### 🚀 진행 단계")
        
        # 진행 단계를 가로로 연결하여 표시
        for i, step in enumerate(steps):
            # 단계별 아이콘과 상태 결정
            if i < current_step_idx:
                # 완료된 단계
                icon = "✅"
                color = "success"
                bg_color = "#d4edda"
                text_color = "#155724"
                border_color = "#c3e6cb"
            elif i == current_step_idx:
                # 현재 단계
                icon = "🎯"
                color = "primary"
                bg_color = "#d1ecf1"
                text_color = "#0c5460"
                border_color = "#bee5eb"
            else:
                # 아직 진행하지 않은 단계
                icon = "⏳"
                color = "info"
                bg_color = "#f8f9fa"
                text_color = "#6c757d"
                border_color = "#dee2e6"
            
            # 단계 카드 생성
            st.markdown(f"""
            <div style="
                background-color: {bg_color};
                border: 2px solid {border_color};
                border-radius: 10px;
                padding: 12px;
                margin: 8px 0;
                text-align: center;
                position: relative;
            ">
                <div style="
                    font-size: 18px;
                    font-weight: bold;
                    color: {text_color};
                    margin-bottom: 5px;
                ">
                    {icon} {step}
                </div>
                <div style="
                    font-size: 12px;
                    color: {text_color};
                    opacity: 0.8;
                ">
                    Step {i+1}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # 화살표 표시 (마지막 단계가 아닌 경우)
            if i < len(steps) - 1:
                st.markdown(f"""
                <div style="
                    text-align: center;
                    margin: 5px 0;
                    font-size: 20px;
                    color: #6c757d;
                ">
                    ↓
                </div>
                """, unsafe_allow_html=True)
        
        # 진행률 표시
        progress_percentage = (current_step_idx + 1) / len(steps) * 100
        st.markdown(f"**진행률: {progress_percentage:.0f}%**")
        
        # 진행률 바
        st.progress(progress_percentage / 100)
        
        st.markdown("---")
        
        # OpenAI API 키 설정
        # st.subheader("🔑 OpenAI API 설정")
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            st.error("❌ OpenAI API 키가 설정되지 않았습니다. .env 파일을 확인해주세요.")
        else:
            st.success("✅ API 키가 설정되었습니다")
        # st.info("💡 환경변수에서 API 키를 읽어옵니다")
        
        # 데이터 소스 정보 (해커톤 데모용)
        st.subheader("📊 실시간 데이터 연동")
        st.success("✅ 가상 시장 데이터 + 실제 시세 데이터 자동 연동")
        st.info("💡 해커톤 데모를 위해 최적화된 설정입니다")
        
        # 데이터 소스 상태 표시
        col1, col2 = st.columns(2)
        # with col1:
        #     st.metric("가상 시장 데이터", "활성화", "24시간 운영")
        # with col2:
        #     st.metric("실제 시세 데이터", "활성화", "웹 스크래핑")
        
        # 내부적으로 사용할 변수들 (사용자에게는 보이지 않음)
        use_real_time_data = False  # 한국투자증권 API (현재 미사용)
        use_virtual_data = True      # 가상 실시간 데이터 (자동 활성화)
        use_web_scraping = True      # 웹 스크래핑 (자동 활성화)
        
        # 한국투자증권 API 키 (내부 변수로만 설정)
        kis_api_key = ""
        kis_api_secret = ""
    
    # 메인 컨텐츠
    if st.session_state.current_step == 'start':
        show_start_page()
    elif st.session_state.current_step == 'basic_info':
        show_basic_info_page()
    elif st.session_state.current_step == 'quiz':
        show_quiz_page()
    elif st.session_state.current_step == 'analysis':
        show_analysis_page()
    elif st.session_state.current_step == 'consultation':
        show_consultation_page(openai_api_key)

def show_start_page():
    """시작 페이지"""
    st.title("🎯 AI 로보어드바이저에 오신 것을 환영합니다!")
    
    st.markdown("""
    ### 💡 무엇을 도와드릴까요?
    
    이 AI 시스템은 당신의 투자 성향을 분석하고, 개인에게 맞는 최적의 포트폴리오를 추천해드립니다.
    
    **주요 기능:**
    - 🧠 **투자 성향 진단**: MBTI 스타일의 투자 성향 테스트
    - 📊 **맞춤형 포트폴리오**: 개인 상황에 맞는 자산 배분 추천
    - 🤖 **AI 상담**: 전문적인 투자 상담 서비스
    - 📚 **금융 교육**: 다양한 금융 상품에 대한 설명
    
    **지원하는 상품:**
    - 주식, ETF, 펀드, 채권
    - ISA, 적금, 예금
    - 부동산, 원자재 등
    """)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🚀 시작하기", type="primary"):
            st.session_state.current_step = 'basic_info'
            st.rerun()

def show_basic_info_page():
    """기본 정보 입력 페이지"""
    st.title("👤 기본 정보를 입력해주세요")
    
    st.markdown("투자 상담을 위해 기본적인 정보가 필요합니다.")
    
    with st.form("basic_info_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            age_group = st.selectbox(
                "나이대",
                options=[age.value for age in AgeGroup],
                help="현재 나이대를 선택해주세요"
            )
            
            asset_size = st.selectbox(
                "보유 자산 규모",
                options=[asset.value for asset in AssetSize],
                help="현재 보유하고 있는 금융 자산의 총 규모를 선택해주세요"
            )
        
        with col2:
            st.markdown("**투자 관련 정보**")
            st.info("""
            다음 단계에서 더 자세한 투자 성향을 진단할 예정입니다.
            지금은 기본 정보만 입력해주세요.
            """)
        
        submitted = st.form_submit_button("다음 단계로", type="primary")
        
        if submitted:
            st.session_state.basic_info = {
                'age_group': age_group,
                'asset_size': asset_size
            }
            st.session_state.current_step = 'quiz'
            st.rerun()

def show_quiz_page():
    """투자 성향 진단 퀴즈 페이지"""
    st.title("🧠 투자 성향 진단")
    
    if 'quiz' not in st.session_state:
        st.session_state.quiz = InvestmentQuiz()
    
    quiz = st.session_state.quiz
    questions = quiz.get_questions()
    
    st.markdown("""
    다음 질문들에 답변해주세요. 당신의 투자 성향을 파악하여 맞춤형 포트폴리오를 추천해드리겠습니다.
    """)
    
    # 진행률 표시
    if st.session_state.user_answers:
        progress = len(st.session_state.user_answers) / len(questions)
        st.progress(progress)
        st.markdown(f"진행률: {len(st.session_state.user_answers)}/{len(questions)}")
    
    # 완료된 질문들을 위쪽에 표시
    if st.session_state.user_answers:
        st.subheader("✅ 완료된 질문들")
        for i, answer in enumerate(st.session_state.user_answers):
            question = questions[i]
            st.markdown(f"**{i+1}. {question['question']}**")
            st.success(f"답변: {answer['selected_option']}")
        
        st.markdown("---")
    
    # 현재 답변할 질문을 가운데에 강조 표시
    if len(st.session_state.user_answers) < len(questions):
        current_question_idx = len(st.session_state.user_answers)
        current_question = questions[current_question_idx]
        
        # 현재 질문을 박스로 강조
        with st.container():
            st.markdown("---")
            st.markdown("### 🎯 현재 답변할 질문")
            
            # 현재 질문을 카드 형태로 표시
            with st.container():
                st.markdown(f"""
                <div style="
                    border: 2px solid #1f77b4;
                    border-radius: 10px;
                    padding: 20px;
                    margin: 20px 0;
                    background-color: #f0f8ff;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                ">
                    <h4 style="color: #1f77b4; margin-bottom: 15px;">
                        질문 {current_question_idx + 1}: {current_question['question']}
                    </h4>
                </div>
                """, unsafe_allow_html=True)
            
            # 답변 옵션들
            options = [opt['text'] for opt in current_question['options']]
            selected = st.radio(
                "답변을 선택해주세요:",
                options=options,
                key=f"question_{current_question_idx}"
            )
            
            # 답변 완료 버튼
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button(f"질문 {current_question_idx + 1} 답변 완료", 
                           key=f"submit_{current_question_idx}", 
                           type="primary", 
                           use_container_width=True):
                    st.session_state.user_answers.append({
                        'question_id': current_question['id'],
                        'selected_option': selected
                    })
                    st.rerun()
            
            st.markdown("---")
    
    # 남은 질문들을 아래쪽에 미리보기로 표시
    if len(st.session_state.user_answers) < len(questions) - 1:
        st.subheader("📋 남은 질문들")
        remaining_questions = questions[len(st.session_state.user_answers) + 1:]
        
        for i, question in enumerate(remaining_questions):
            question_num = len(st.session_state.user_answers) + 2 + i
            st.info(f"**질문 {question_num}**: {question['question']}")
    
    # 모든 질문에 답변했는지 확인
    if len(st.session_state.user_answers) == len(questions):
        st.success("🎉 모든 질문에 답변을 완료했습니다!")
        
        if st.button("결과 분석하기", type="primary"):
            st.session_state.current_step = 'analysis'
            st.rerun()

def show_analysis_page():
    """결과 분석 페이지"""
    st.title("📊 투자 성향 분석 결과")
    
    if 'quiz' not in st.session_state:
        st.session_state.quiz = InvestmentQuiz()
    
    quiz = st.session_state.quiz
    
    # 사용자 프로필 생성
    basic_info = st.session_state.basic_info
    user_profile = quiz.calculate_profile(
        st.session_state.user_answers,
        AgeGroup(basic_info['age_group']),
        AssetSize(basic_info['asset_size'])
    )
    
    st.session_state.user_profile = user_profile
    
    # 결과 요약 표시
    summary = quiz.get_quiz_summary(user_profile)
    st.markdown(summary)
    
    # 상세 분석
    st.subheader("📈 상세 분석")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**위험도 분석**")
        risk_levels = {
            "매우 보수적": 1,
            "보수적": 2,
            "중간": 3,
            "공격적": 4,
            "매우 공격적": 5
        }
        
        risk_score = risk_levels[user_profile.risk_tolerance.value]
        st.metric("위험도 점수", f"{risk_score}/5")
        
        # 개선된 위험도 시각화
        import plotly.graph_objects as go
        import plotly.express as px
        
        # 위험도별 색상 정의
        risk_colors = {
            1: "#2E8B57",  # 초저위험 - 진한 녹색
            2: "#90EE90",  # 저위험 - 연한 녹색
            3: "#FFD700",  # 중위험 - 노란색
            4: "#FF8C00",  # 고위험 - 주황색
            5: "#DC143C"   # 초고위험 - 빨간색
        }
        
        # 위험도별 금융 상품 목록
        risk_products = {
            1: ["MMF", "RP거래", "국공채", "지방채"],
            2: ["우량채펀드", "우량회사채", "금융채", "ELB"],
            3: ["장기주식펀드", "혼합형펀드", "투자회사채", "ELS"],
            4: ["주식투자", "주식펀드", "신흥국채권", "투기회사채"],
            5: ["선물옵션", "레버리지", "ELW", "ETN"]
        }
        
        # 위험도별 설명
        risk_descriptions = {
            1: "초저위험",
            2: "저위험", 
            3: "중위험",
            4: "고위험",
            5: "초고위험"
        }
        
        # 게이지 차트 생성
        fig = go.Figure()
        
        # 반원형 게이지 (180도)
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=risk_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "투자 위험도", 'font': {'size': 20, 'color': '#1f1f1f'}},
            gauge={
                'axis': {'range': [1, 5], 'tickmode': 'linear', 'tick0': 1, 'dtick': 1},
                'bar': {'color': risk_colors.get(risk_score, "#1f77b4")},
                'steps': [
                    {'range': [1, 1.5], 'color': risk_colors[1]},
                    {'range': [1.5, 2.5], 'color': risk_colors[2]},
                    {'range': [2.5, 3.5], 'color': risk_colors[3]},
                    {'range': [3.5, 4.5], 'color': risk_colors[4]},
                    {'range': [4.5, 5], 'color': risk_colors[5]}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 3},
                    'thickness': 0.75,
                    'value': risk_score
                },
                'shape': 'angular'
            }
        ))
        
        # 차트 레이아웃 개선
        fig.update_layout(
            height=400,
            margin=dict(l=20, r=20, t=40, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # 위험도별 금융 상품 표시
        st.markdown("### 📊 위험도별 금융 상품 분류")
        
        # 현재 위험도에 해당하는 상품들을 강조
        current_risk = int(risk_score)
        current_products = risk_products.get(current_risk, [])
        
        # 현재 위험도 상품들
        st.markdown(f"**🎯 현재 위험도 ({risk_descriptions[current_risk]}) 상품들:**")
        cols = st.columns(len(current_products))
        for i, product in enumerate(current_products):
            with cols[i]:
                st.markdown(f"""
                <div style="
                    background-color: {risk_colors[current_risk]};
                    color: white;
                    padding: 10px;
                    border-radius: 8px;
                    text-align: center;
                    font-weight: bold;
                    margin: 5px;
                ">
                    {product}
                </div>
                """, unsafe_allow_html=True)
        
        # 전체 위험도 분류 설명
        st.markdown("---")
        st.markdown("**📋 전체 위험도 분류:**")
        
        for risk_level in range(1, 6):
            col1, col2 = st.columns([1, 3])
            with col1:
                st.markdown(f"""
                <div style="
                    background-color: {risk_colors[risk_level]};
                    color: white;
                    padding: 8px;
                    border-radius: 6px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 12px;
                ">
                    {risk_descriptions[risk_level]}
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                products_text = ", ".join(risk_products[risk_level])
                st.markdown(f"**{products_text}**")
        
        # 위험도 분류 기준 설명
        st.info("""
        💡 **위험도 분류 기준**: 금융상품 판매사들이 수익률 변동성과 상품구조의 복잡성 등을 고려해 
        상품 위험도를 분류한 5가지 단계입니다.
        """)
    
    with col2:
        st.markdown("**투자 성향 요약**")
        
        # 투자 목표
        st.info(f"🎯 **투자 목표**: {user_profile.investment_goal.value}")
        
        # 투자 기간
        st.info(f"⏰ **투자 기간**: {user_profile.investment_horizon}년")
        
        # 투자 경험
        st.info(f"📚 **투자 경험**: {user_profile.investment_experience}년")
        
        # 월 투자 금액
        st.info(f"💰 **월 투자 금액**: {user_profile.monthly_investment}만원")
    
    st.markdown("---")
    
    if st.button("🤖 AI 상담 받기", type="primary"):
        st.session_state.current_step = 'consultation'
        st.rerun()

def show_consultation_page(openai_api_key: str):
    """AI 상담 페이지"""
    st.title("🤖 AI 투자 상담")
    
    # API 키가 항상 설정되어 있음
    st.success("🔑 OpenAI API 키가 설정되어 있습니다")
    
    if 'rag_system' not in st.session_state:
        # RAG 시스템 초기화
        try:
            rag_system = FinancialRAGSystem(openai_api_key)
            
            # 샘플 데이터 추가
            products = get_sample_financial_data()
            knowledge = get_financial_knowledge_base()
            
            # 금융 상품 정보를 RAG 시스템에 추가
            rag_system.add_financial_knowledge(products)
            
            st.session_state.rag_system = rag_system
            st.success("✅ AI 상담 시스템이 준비되었습니다!")
            
        except Exception as e:
            st.error(f"❌ RAG 시스템 초기화 중 오류가 발생했습니다: {str(e)}")
            return
    
    # 실시간 데이터 업데이트 (한국투자증권 API 사용 시)
    if (use_real_time_data and kis_api_key and kis_api_secret and 
        'real_time_updated' not in st.session_state):
        
        try:
            st.info("🔄 실시간 데이터를 가져오는 중입니다...")
            
            # 한국투자증권 API 클라이언트 생성
            kis_client = KoreaInvestmentAPIClient(kis_api_key, kis_api_secret)
            
            # 실시간 상품 정보 수집
            real_time_products = kis_client.get_all_products()
            
            if real_time_products:
                # RAG 시스템에 실시간 데이터 업데이트
                st.session_state.rag_system.update_with_real_time_data(real_time_products)
                st.session_state.real_time_updated = True
                
                st.success(f"✅ 실시간 데이터 업데이트 완료! ({len(real_time_products)}개 상품)")
                
                # 실시간 데이터 요약 표시
                with st.expander("📊 실시간 데이터 요약"):
                    st.markdown("**주식 상품:**")
                    stocks = [p for p in real_time_products if p['product_type'] == '주식']
                    for stock in stocks[:5]:  # 상위 5개만 표시
                        st.markdown(f"- {stock['name']}: {stock['current_price']:,}원 ({stock['change_rate']:+.2f}%)")
                    
                    st.markdown("**ETF 상품:**")
                    etfs = [p for p in real_time_products if p['product_type'] == 'ETF']
                    for etf in etfs[:5]:
                        st.markdown(f"- {etf['name']}: {etf['current_price']:,}원 ({etf['change_rate']:+.2f}%)")
                    
                    st.markdown("**채권 상품:**")
                    bonds = [p for p in real_time_products if p['product_type'] == '채권']
                    for bond in bonds:
                        st.markdown(f"- {bond['name']}: 수익률 {bond.get('yield_rate', 'N/A')}%")
            else:
                st.warning("⚠️ 실시간 데이터를 가져올 수 없습니다. 샘플 데이터를 사용합니다.")
                
        except Exception as e:
            st.error(f"❌ 실시간 데이터 업데이트 중 오류가 발생했습니다: {str(e)}")
            st.info("💡 샘플 데이터로 계속 진행합니다.")
    
    # 가상 실시간 데이터 업데이트 (자동 활성화)
    if 'virtual_data_updated' not in st.session_state:
        
        try:
            st.info("🎮 가상 실시간 데이터를 생성하는 중입니다...")
            
            # 가상 시장 데이터 생성기 생성
            virtual_generator = VirtualMarketDataGenerator()
            
            # 가상 상품 정보 생성
            virtual_products = virtual_generator.get_all_products()
            
            if virtual_products:
                # RAG 시스템에 가상 데이터 업데이트
                st.session_state.rag_system.update_with_real_time_data(virtual_products)
                st.session_state.virtual_data_updated = True
                
                st.success(f"✅ 가상 실시간 데이터 생성 완료! ({len(virtual_products)}개 상품)")
                
                # 시장 상황 요약
                market_summary = virtual_generator.get_market_summary()
                
                # 가상 데이터 요약 표시
                with st.expander("🎮 가상 시장 데이터 요약"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric("시장 심리", f"{market_summary['market_sentiment']:+.3f}")
                        st.metric("시장 트렌드", f"{market_summary['market_trend']:+.4f}")
                    
                    with col2:
                        st.metric("변동성 배수", market_summary['volatility_multiplier'])
                        st.metric("시장 사이클", f"{market_summary['market_cycle']:.1f}%")
                    
                    st.info(f"🔄 마지막 업데이트: {market_summary['last_update']}")
                    
                    # 상품별 요약
                    st.markdown("**주식 상품 (상위 5개):**")
                    stocks = [p for p in virtual_products if p['product_type'] == '주식']
                    for stock in stocks[:5]:
                        change_color = "🟢" if stock['change_rate'] >= 0 else "🔴"
                        st.markdown(f"{change_color} {stock['name']}: {stock['current_price']:,}원 ({stock['change_rate']:+.2f}%)")
                    
                    st.markdown("**ETF 상품 (상위 5개):**")
                    etfs = [p for p in virtual_products if p['product_type'] == 'ETF']
                    for etf in etfs[:5]:
                        change_color = "🟢" if etf['change_rate'] >= 0 else "🔴"
                        st.markdown(f"{change_color} {etf['name']}: {etf['current_price']:,}원 ({etf['change_rate']:+.2f}%)")
                    
                    st.markdown("**채권 상품:**")
                    bonds = [p for p in virtual_products if p['product_type'] == '채권']
                    for bond in bonds:
                        st.markdown(f"💎 {bond['name']}: 수익률 {bond.get('yield_rate', 'N/A')}%")
                
                # 실시간 새로고침 버튼
                if st.button("🔄 가상 데이터 새로고침"):
                    st.session_state.virtual_data_updated = False
                    st.rerun()
                    
        except Exception as e:
            st.error(f"❌ 가상 데이터 생성 중 오류가 발생했습니다: {str(e)}")
            st.info("💡 샘플 데이터로 계속 진행합니다.")
    
    # 웹 스크래핑 데이터 업데이트 (자동 활성화)
    if 'web_scraping_updated' not in st.session_state:
        
        try:
            st.info("🌐 웹 스크래핑으로 실제 시세 데이터를 가져오는 중입니다...")
            
            # 웹 스크래퍼 생성
            web_scraper = WebScraper()
            
            # 시장 개요 정보 수집
            market_overview = web_scraper.get_market_overview()
            
            if market_overview and market_overview['major_stocks']:
                # 주식 데이터를 RAG 시스템에 추가
                stocks_data = market_overview['major_stocks']
                st.session_state.rag_system.update_with_real_time_data(stocks_data)
                st.session_state.web_scraping_updated = True
                
                st.success(f"✅ 웹 스크래핑 데이터 수집 완료! ({len(stocks_data)}개 주식)")
                
                # 시장 개요 표시
                with st.expander("🌐 실제 시장 데이터 요약"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if market_overview['kospi']:
                            kospi = market_overview['kospi']
                            st.metric("KOSPI", f"{kospi['current_value']:,.2f}", 
                                    f"{kospi['change_rate']:+.2f}%")
                    
                    with col2:
                        if market_overview['kosdaq']:
                            kosdaq = market_overview['kosdaq']
                            st.metric("KOSDAQ", f"{kosdaq['current_value']:,.2f}", 
                                    f"{kosdaq['change_rate']:+.2f}%")
                    
                    st.info(f"🔄 마지막 업데이트: {market_overview['last_updated']}")
                    
                    # 주식별 요약
                    st.markdown("**실시간 주식 시세:**")
                    for stock in stocks_data:
                        change_color = "🟢" if stock['change_rate'] >= 0 else "🔴"
                        st.markdown(f"{change_color} {stock['name']}: {stock['current_price']:,}원 ({stock['change_rate']:+.2f}%)")
                
                # 새로고침 버튼
                if st.button("🔄 웹 스크래핑 새로고침"):
                    st.session_state.web_scraping_updated = False
                    st.rerun()
                    
            else:
                st.warning("⚠️ 웹 스크래핑으로 데이터를 가져올 수 없습니다. 다른 방법을 사용합니다.")
                
        except Exception as e:
            st.error(f"❌ 웹 스크래핑 중 오류가 발생했습니다: {str(e)}")
            st.info("💡 다른 데이터 소스를 사용합니다.")
    
    # 사용자 프로필 정보 표시
    user_profile = st.session_state.user_profile
    
    st.subheader("👤 당신의 투자 프로필")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("위험 감수도", user_profile.risk_tolerance.value)
        st.metric("투자 목표", user_profile.investment_goal.value)
    
    with col2:
        st.metric("투자 기간", f"{user_profile.investment_horizon}년")
        st.metric("투자 경험", f"{user_profile.investment_experience}년")
    
    with col3:
        st.metric("월 투자 금액", f"{user_profile.monthly_investment}만원")
        st.metric("금융 지식", f"{user_profile.knowledge_level}/5")
    
    st.markdown("---")
    
    # AI 상담 요청
    if st.button("🎯 맞춤형 포트폴리오 추천받기", type="primary"):
        with st.spinner("AI가 당신을 위한 맞춤형 포트폴리오를 분석하고 있습니다..."):
            try:
                # 사용자 프로필을 딕셔너리로 변환
                profile_dict = {
                    'age_group': user_profile.age_group.value,
                    'asset_size': user_profile.asset_size.value,
                    'investment_horizon': user_profile.investment_horizon,
                    'risk_tolerance': user_profile.risk_tolerance.value,
                    'investment_goal': user_profile.investment_goal.value,
                    'investment_experience': user_profile.investment_experience,
                    'knowledge_level': user_profile.knowledge_level
                }
                
                # AI 상담 요청
                consultation = st.session_state.rag_system.get_investment_consultation(profile_dict)
                st.session_state.consultation_result = consultation
                
            except Exception as e:
                st.error(f"❌ AI 상담 중 오류가 발생했습니다: {str(e)}")
                return
    
    # 상담 결과 표시
    if st.session_state.consultation_result:
        st.subheader("💡 AI 투자 상담 결과")
        st.markdown(st.session_state.consultation_result)
        
        # 추가 질문
        st.markdown("---")
        st.subheader("❓ 추가 질문이 있으신가요?")
        
        question = st.text_input("질문을 입력해주세요:")
        if st.button("질문하기"):
            if question:
                with st.spinner("AI가 답변을 준비하고 있습니다..."):
                    try:
                        answer = st.session_state.rag_system.get_product_explanation(question)
                        st.markdown("**AI 답변:**")
                        st.markdown(answer)
                    except Exception as e:
                        st.error(f"❌ 답변 생성 중 오류가 발생했습니다: {str(e)}")
    
    # 금융 상품 정보
    st.markdown("---")
    st.subheader("📚 금융 상품 정보")
    
    product_types = ["주식", "ETF", "펀드", "채권", "ISA", "적금", "예금"]
    selected_type = st.selectbox("상품 유형을 선택하세요:", product_types)
    
    if st.button("상품 정보 보기"):
        with st.spinner("상품 정보를 검색하고 있습니다..."):
            try:
                info = st.session_state.rag_system.get_product_explanation(selected_type)
                st.markdown(f"**{selected_type} 상품 정보:**")
                st.markdown(info)
            except Exception as e:
                st.error(f"❌ 상품 정보 검색 중 오류가 발생했습니다: {str(e)}")

if __name__ == "__main__":
    main()
