from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class RiskTolerance(str, Enum):
    VERY_CONSERVATIVE = "매우 보수적"
    CONSERVATIVE = "보수적"
    MODERATE = "중간"
    AGGRESSIVE = "공격적"
    VERY_AGGRESSIVE = "매우 공격적"

class InvestmentGoal(str, Enum):
    CAPITAL_PRESERVATION = "자본 보존"
    INCOME_GENERATION = "수익 창출"
    GROWTH = "성장"
    SPECULATION = "투기"

class AgeGroup(str, Enum):
    TWENTIES = "20대"
    THIRTIES = "30대"
    FORTIES = "40대"
    FIFTIES = "50대"
    SIXTIES_PLUS = "60대 이상"

class AssetSize(str, Enum):
    SMALL = "1천만원 미만"
    MEDIUM = "1천만원 - 5천만원"
    LARGE = "5천만원 - 1억원"
    VERY_LARGE = "1억원 이상"

class UserProfile(BaseModel):
    """사용자 투자 프로필"""
    
    # 기본 정보
    age_group: AgeGroup
    asset_size: AssetSize
    investment_horizon: int = Field(description="투자 기간 (년)")
    
    # 투자 성향
    risk_tolerance: RiskTolerance
    investment_goal: InvestmentGoal
    
    # 투자 경험
    investment_experience: int = Field(description="투자 경험 (년)")
    knowledge_level: int = Field(description="금융 지식 수준 (1-5)")
    
    # 투자 선호도
    preferred_products: List[str] = Field(default_factory=list, description="선호하는 상품 유형")
    monthly_investment: int = Field(description="월 투자 금액 (만원)")
    
    # 제약사항
    liquidity_needs: int = Field(description="유동성 필요도 (1-5)")
    tax_consideration: bool = Field(description="세금 고려 여부")

class InvestmentRecommendation(BaseModel):
    """투자 추천 결과"""
    
    portfolio_allocation: dict = Field(description="자산 배분 비율")
    recommended_products: List[dict] = Field(description="추천 상품 목록")
    risk_score: float = Field(description="위험도 점수 (1-10)")
    expected_return: float = Field(description="예상 수익률 (%)")
    reasoning: str = Field(description="추천 이유")
    warnings: List[str] = Field(description="주의사항")
