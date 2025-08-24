from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class ProductType(str, Enum):
    STOCK = "주식"
    BOND = "채권"
    ETF = "ETF"
    MUTUAL_FUND = "펀드"
    ISA = "ISA"
    SAVINGS = "적금"
    DEPOSIT = "예금"
    REAL_ESTATE = "부동산"
    COMMODITY = "원자재"

class RiskLevel(str, Enum):
    VERY_LOW = "매우 낮음"
    LOW = "낮음"
    MEDIUM = "보통"
    HIGH = "높음"
    VERY_HIGH = "매우 높음"

class FinancialProduct(BaseModel):
    """금융 상품 기본 정보"""
    
    # 기본 정보
    product_id: str
    name: str
    product_type: ProductType
    issuer: str
    description: str
    
    # 수익률 정보
    expected_return_min: float = Field(description="최소 예상 수익률 (%)")
    expected_return_max: float = Field(description="최대 예상 수익률 (%)")
    historical_return: Optional[float] = Field(description="과거 수익률 (%)")
    
    # 위험도
    risk_level: RiskLevel
    volatility: float = Field(description="변동성 (%)")
    
    # 비용
    management_fee: float = Field(description="관리 수수료 (%)")
    entry_fee: Optional[float] = Field(description="가입 수수료 (%)")
    
    # 투자 조건
    min_investment: int = Field(description="최소 투자 금액 (만원)")
    liquidity: int = Field(description="유동성 (1-5, 5가 가장 유동적)")
    
    # 특징
    features: List[str] = Field(description="상품 특징")
    suitable_for: List[str] = Field(description="적합한 투자자 유형")
    
    # 세금 정보
    tax_advantage: bool = Field(description="세금 혜택 여부")
    tax_notes: Optional[str] = Field(description="세금 관련 참고사항")

class Stock(BaseModel):
    """주식 상품"""
    base: FinancialProduct
    ticker: str
    sector: str
    market_cap: str
    dividend_yield: Optional[float]
    pe_ratio: Optional[float]
    pb_ratio: Optional[float]

class ETF(BaseModel):
    """ETF 상품"""
    base: FinancialProduct
    underlying_index: str
    tracking_error: float
    rebalancing_frequency: str
    asset_class: str

class MutualFund(BaseModel):
    """펀드 상품"""
    base: FinancialProduct
    fund_manager: str
    fund_size: str
    benchmark: str
    active_management: bool

class ISA(BaseModel):
    """ISA 상품"""
    base: FinancialProduct
    annual_limit: int
    withdrawal_penalty: Optional[str]
    government_backing: bool

class Savings(BaseModel):
    """적금 상품"""
    base: FinancialProduct
    interest_rate: float
    term_months: int
    early_withdrawal_penalty: Optional[str]
    compound_frequency: str

class Deposit(BaseModel):
    """예금 상품"""
    base: FinancialProduct
    interest_rate: float
    term_months: int
    early_withdrawal_allowed: bool
    compound_frequency: str
