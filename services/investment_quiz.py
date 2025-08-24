from typing import List, Dict, Any
from models.user_profile import (
    RiskTolerance, InvestmentGoal, AgeGroup, AssetSize,
    UserProfile
)

class InvestmentQuiz:
    """투자 성향 진단 퀴즈"""
    
    def __init__(self):
        self.questions = self._initialize_questions()
        self.risk_scores = {
            'VERY_CONSERVATIVE': 1,
            'CONSERVATIVE': 2,
            'MODERATE': 3,
            'AGGRESSIVE': 4,
            'VERY_AGGRESSIVE': 5
        }
    
    def _initialize_questions(self) -> List[Dict[str, Any]]:
        """퀴즈 질문 초기화"""
        return [
            {
                "id": 1,
                "category": "risk_tolerance",
                "question": "투자로 손실이 발생했을 때 어떻게 반응하시나요?",
                "options": [
                    {"text": "매우 당황하고 투자를 중단하고 싶다", "score": 1, "risk": "VERY_CONSERVATIVE"},
                    {"text": "걱정되지만 기다려본다", "score": 2, "risk": "CONSERVATIVE"},
                    {"text": "평소와 다름없이 유지한다", "score": 3, "risk": "MODERATE"},
                    {"text": "더 적극적으로 투자한다", "score": 4, "risk": "AGGRESSIVE"},
                    {"text": "손실을 기회로 보고 대폭 투자한다", "score": 5, "risk": "VERY_AGGRESSIVE"}
                ]
            },
            {
                "id": 2,
                "category": "investment_goal",
                "question": "투자의 주요 목적은 무엇인가요?",
                "options": [
                    {"text": "자본 보존이 최우선이다", "score": 1, "goal": "CAPITAL_PRESERVATION"},
                    {"text": "안정적인 수익을 원한다", "score": 2, "goal": "INCOME_GENERATION"},
                    {"text": "적당한 성장을 원한다", "score": 3, "goal": "GROWTH"},
                    {"text": "높은 수익을 추구한다", "score": 4, "goal": "SPECULATION"}
                ]
            },
            {
                "id": 3,
                "category": "time_horizon",
                "question": "언제까지 투자할 계획인가요?",
                "options": [
                    {"text": "1년 이내", "score": 1, "horizon": 1},
                    {"text": "1-3년", "score": 2, "horizon": 2},
                    {"text": "3-5년", "score": 3, "horizon": 3},
                    {"text": "5-10년", "score": 4, "horizon": 7},
                    {"text": "10년 이상", "score": 5, "horizon": 15}
                ]
            },
            {
                "id": 4,
                "category": "market_volatility",
                "question": "시장이 급락했을 때 어떻게 하시겠나요?",
                "options": [
                    {"text": "모든 투자를 매도한다", "score": 1, "risk": "VERY_CONSERVATIVE"},
                    {"text": "일부만 매도한다", "score": 2, "risk": "CONSERVATIVE"},
                    {"text": "현재 포지션을 유지한다", "score": 3, "risk": "MODERATE"},
                    {"text": "더 많이 매수한다", "score": 4, "risk": "AGGRESSIVE"},
                    {"text": "대폭 매수한다", "score": 5, "risk": "VERY_AGGRESSIVE"}
                ]
            },
            {
                "id": 5,
                "category": "investment_experience",
                "question": "금융 투자 경험이 얼마나 되나요?",
                "options": [
                    {"text": "전혀 없다", "score": 1, "experience": 0},
                    {"text": "1년 미만", "score": 2, "experience": 0.5},
                    {"text": "1-3년", "score": 3, "experience": 2},
                    {"text": "3-5년", "score": 4, "experience": 4},
                    {"text": "5년 이상", "score": 5, "experience": 7}
                ]
            },
            {
                "id": 6,
                "category": "knowledge_level",
                "question": "금융 지식 수준을 어떻게 평가하시나요?",
                "options": [
                    {"text": "전혀 모른다", "score": 1, "knowledge": 1},
                    {"text": "기초적인 수준", "score": 2, "knowledge": 2},
                    {"text": "보통 수준", "score": 3, "knowledge": 3},
                    {"text": "상당한 수준", "score": 4, "knowledge": 4},
                    {"text": "전문가 수준", "score": 5, "knowledge": 5}
                ]
            },
            {
                "id": 7,
                "category": "liquidity_needs",
                "question": "언제든지 현금이 필요할 수 있나요?",
                "options": [
                    {"text": "매우 자주 필요하다", "score": 1, "liquidity": 1},
                    {"text": "가끔 필요하다", "score": 2, "liquidity": 2},
                    {"text": "보통이다", "score": 3, "liquidity": 3},
                    {"text": "거의 필요 없다", "score": 4, "liquidity": 4},
                    {"text": "전혀 필요 없다", "score": 5, "liquidity": 5}
                ]
            },
            {
                "id": 8,
                "category": "monthly_investment",
                "question": "월 투자 가능 금액은 얼마인가요?",
                "options": [
                    {"text": "10만원 미만", "score": 1, "amount": 5},
                    {"text": "10-30만원", "score": 2, "amount": 20},
                    {"text": "30-50만원", "score": 3, "amount": 40},
                    {"text": "50-100만원", "score": 4, "amount": 75},
                    {"text": "100만원 이상", "score": 5, "amount": 150}
                ]
            }
        ]
    
    def get_questions(self) -> List[Dict[str, Any]]:
        """퀴즈 질문 반환"""
        return self.questions
    
    def calculate_profile(self, answers: List[Dict[str, Any]], 
                         age_group: AgeGroup, asset_size: AssetSize) -> UserProfile:
        """답변을 바탕으로 사용자 프로필 생성"""
        
        # 기본값 초기화
        risk_scores = []
        investment_goals = []
        time_horizons = []
        experiences = []
        knowledge_levels = []
        liquidity_needs = []
        monthly_amounts = []
        
        # 답변 분석
        for answer in answers:
            question = next(q for q in self.questions if q['id'] == answer['question_id'])
            selected_option = next(opt for opt in question['options'] if opt['text'] == answer['selected_option'])
            
            if question['category'] == 'risk_tolerance':
                risk_scores.append(selected_option['score'])
            elif question['category'] == 'investment_goal':
                investment_goals.append(selected_option['goal'])
            elif question['category'] == 'time_horizon':
                time_horizons.append(selected_option['horizon'])
            elif question['category'] == 'investment_experience':
                experiences.append(selected_option['experience'])
            elif question['category'] == 'knowledge_level':
                knowledge_levels.append(selected_option['knowledge'])
            elif question['category'] == 'liquidity_needs':
                liquidity_needs.append(selected_option['liquidity'])
            elif question['category'] == 'monthly_investment':
                monthly_amounts.append(selected_option['amount'])
        
        # 평균값 계산
        avg_risk_score = sum(risk_scores) / len(risk_scores) if risk_scores else 3
        avg_time_horizon = sum(time_horizons) / len(time_horizons) if time_horizons else 5
        avg_experience = sum(experiences) / len(experiences) if experiences else 1
        avg_knowledge = sum(knowledge_levels) / len(knowledge_levels) if knowledge_levels else 3
        avg_liquidity = sum(liquidity_needs) / len(liquidity_needs) if liquidity_needs else 3
        avg_monthly = sum(monthly_amounts) / len(monthly_amounts) if monthly_amounts else 30
        
        # 위험 감수도 결정
        if avg_risk_score <= 1.5:
            risk_tolerance = RiskTolerance.VERY_CONSERVATIVE
        elif avg_risk_score <= 2.5:
            risk_tolerance = RiskTolerance.CONSERVATIVE
        elif avg_risk_score <= 3.5:
            risk_tolerance = RiskTolerance.MODERATE
        elif avg_risk_score <= 4.5:
            risk_tolerance = RiskTolerance.AGGRESSIVE
        else:
            risk_tolerance = RiskTolerance.VERY_AGGRESSIVE
        
        # 투자 목표 결정 (가장 많이 선택된 것)
        if investment_goals:
            from collections import Counter
            goal_counter = Counter(investment_goals)
            most_common_goal = goal_counter.most_common(1)[0][0]
            print(f"Debug: most_common_goal = {most_common_goal}, type = {type(most_common_goal)}")
            print(f"Debug: Available InvestmentGoal values = {[e.value for e in InvestmentGoal]}")
            try:
                investment_goal = InvestmentGoal(most_common_goal)
            except ValueError as e:
                print(f"Debug: ValueError when creating InvestmentGoal: {e}")
                # enum 값이 유효하지 않으면 기본값 사용
                investment_goal = InvestmentGoal.GROWTH
        else:
            investment_goal = InvestmentGoal.GROWTH
        
        # 사용자 프로필 생성
        profile = UserProfile(
            age_group=age_group,
            asset_size=asset_size,
            investment_horizon=int(avg_time_horizon),
            risk_tolerance=risk_tolerance,
            investment_goal=investment_goal,
            investment_experience=int(avg_experience),
            knowledge_level=int(avg_knowledge),
            preferred_products=[],
            monthly_investment=int(avg_monthly),
            liquidity_needs=int(avg_liquidity),
            tax_consideration=True  # 기본값
        )
        
        return profile
    
    def get_quiz_summary(self, profile: UserProfile) -> str:
        """퀴즈 결과 요약"""
        
        risk_description = {
            RiskTolerance.VERY_CONSERVATIVE: "매우 보수적인 투자자",
            RiskTolerance.CONSERVATIVE: "보수적인 투자자",
            RiskTolerance.MODERATE: "균형잡힌 투자자",
            RiskTolerance.AGGRESSIVE: "공격적인 투자자",
            RiskTolerance.VERY_AGGRESSIVE: "매우 공격적인 투자자"
        }
        
        goal_description = {
            InvestmentGoal.CAPITAL_PRESERVATION: "자본 보존",
            InvestmentGoal.INCOME_GENERATION: "수익 창출",
            InvestmentGoal.GROWTH: "성장",
            InvestmentGoal.SPECULATION: "투기"
        }
        
        summary = f"""
        ## 🎯 투자 성향 진단 결과
        
        **투자 성향**: {risk_description[profile.risk_tolerance]}
        **투자 목표**: {goal_description[profile.investment_goal]}
        **투자 기간**: {profile.investment_horizon}년
        **투자 경험**: {profile.investment_experience}년
        **금융 지식**: {profile.knowledge_level}/5
        
        **월 투자 금액**: {profile.monthly_investment}만원
        **유동성 필요도**: {profile.liquidity_needs}/5
        
        ---
        
        이제 AI가 당신에게 맞는 맞춤형 포트폴리오를 추천해드릴게요!
        """
        
        return summary
