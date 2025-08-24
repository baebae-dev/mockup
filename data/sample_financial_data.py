from typing import List, Dict, Any
from models.financial_products import ProductType, RiskLevel

def get_sample_financial_data() -> List[Dict[str, Any]]:
    """샘플 금융 상품 데이터"""
    
    return [
        # 주식 상품
        {
            "product_id": "STOCK_001",
            "name": "삼성전자",
            "product_type": ProductType.STOCK,
            "issuer": "삼성전자",
            "description": "한국의 대표적인 전자제품 제조업체로, 반도체, 스마트폰, 가전제품 등을 생산하는 글로벌 기업입니다.",
            "expected_return_min": 5.0,
            "expected_return_max": 15.0,
            "historical_return": 12.5,
            "risk_level": RiskLevel.MEDIUM,
            "volatility": 25.0,
            "management_fee": 0.0,
            "entry_fee": 0.0,
            "min_investment": 10,
            "liquidity": 5,
            "features": ["배당금 지급", "글로벌 기업", "안정적 성장"],
            "suitable_for": ["성장 투자자", "배당 투자자", "중기 투자자"]
        },
        
        # ETF 상품
        {
            "product_id": "ETF_001",
            "name": "KODEX 200",
            "product_type": ProductType.ETF,
            "issuer": "한국투자신탁운용",
            "description": "KOSPI 200 지수를 추종하는 상장지수펀드(ETF)로, 한국 대표 기업들의 주가 움직임을 반영합니다.",
            "expected_return_min": 6.0,
            "expected_return_max": 12.0,
            "historical_return": 8.5,
            "risk_level": RiskLevel.MEDIUM,
            "volatility": 20.0,
            "management_fee": 0.15,
            "entry_fee": 0.0,
            "min_investment": 5,
            "liquidity": 5,
            "features": ["분산 투자", "낮은 수수료", "투명한 운용"],
            "suitable_for": ["초보 투자자", "분산 투자자", "장기 투자자"]
        },
        
        # 펀드 상품
        {
            "product_id": "FUND_001",
            "name": "미래에셋 글로벌 혼합자산",
            "product_type": ProductType.MUTUAL_FUND,
            "issuer": "미래에셋자산운용",
            "description": "글로벌 주식과 채권에 분산 투자하여 안정성과 수익성을 동시에 추구하는 혼합자산 펀드입니다.",
            "expected_return_min": 4.0,
            "expected_return_max": 10.0,
            "historical_return": 6.8,
            "risk_level": RiskLevel.LOW,
            "volatility": 15.0,
            "management_fee": 1.5,
            "entry_fee": 0.0,
            "min_investment": 100,
            "liquidity": 3,
            "features": ["글로벌 분산", "전문가 운용", "리스크 관리"],
            "suitable_for": ["보수적 투자자", "글로벌 투자자", "퇴직 준비자"]
        },
        
        # 채권 상품
        {
            "product_id": "BOND_001",
            "name": "국채 10년물",
            "product_type": ProductType.BOND,
            "issuer": "대한민국 정부",
            "description": "정부가 발행하는 10년 만기 국채로, 원금과 이자를 정부가 보장하는 가장 안전한 투자 상품입니다.",
            "expected_return_min": 2.5,
            "expected_return_max": 4.0,
            "historical_return": 3.2,
            "risk_level": RiskLevel.VERY_LOW,
            "volatility": 5.0,
            "management_fee": 0.0,
            "entry_fee": 0.0,
            "min_investment": 1000,
            "liquidity": 4,
            "features": ["정부 보장", "안정적 수익", "낮은 위험"],
            "suitable_for": ["보수적 투자자", "자본 보존자", "고령 투자자"]
        },
        
        # ISA 상품
        {
            "product_id": "ISA_001",
            "name": "KB국민 ISA",
            "product_type": ProductType.ISA,
            "issuer": "KB국민은행",
            "description": "개인신용정보보호법에 따라 개인정보를 보호하면서 투자할 수 있는 개인정보보호 투자상품입니다.",
            "expected_return_min": 3.0,
            "expected_return_max": 8.0,
            "historical_return": 5.5,
            "risk_level": RiskLevel.LOW,
            "volatility": 12.0,
            "management_fee": 0.5,
            "entry_fee": 0.0,
            "min_investment": 50,
            "liquidity": 4,
            "features": ["개인정보 보호", "세금 혜택", "안전한 운용"],
            "suitable_for": ["개인정보 중시자", "세금 혜택 추구자", "안전 투자자"]
        },
        
        # 적금 상품
        {
            "product_id": "SAVINGS_001",
            "name": "KB국민 스마트 적금",
            "product_type": ProductType.SAVINGS,
            "issuer": "KB국민은행",
            "description": "온라인으로 가입할 수 있는 디지털 적금 상품으로, 기존 적금보다 높은 금리를 제공합니다.",
            "expected_return_min": 2.8,
            "expected_return_max": 3.5,
            "historical_return": 3.1,
            "risk_level": RiskLevel.VERY_LOW,
            "volatility": 0.0,
            "management_fee": 0.0,
            "entry_fee": 0.0,
            "min_investment": 10,
            "liquidity": 2,
            "features": ["높은 금리", "온라인 가입", "자동 이체"],
            "suitable_for": ["초보 투자자", "안전 추구자", "정기 저축자"]
        },
        
        # 예금 상품
        {
            "product_id": "DEPOSIT_001",
            "name": "신한은행 프리미엄 예금",
            "product_type": ProductType.DEPOSIT,
            "issuer": "신한은행",
            "description": "일정 기간 동안 예치하면 만기에 원금과 이자를 지급하는 가장 전통적인 예금 상품입니다.",
            "expected_return_min": 2.0,
            "expected_return_max": 3.0,
            "historical_return": 2.5,
            "risk_level": RiskLevel.VERY_LOW,
            "volatility": 0.0,
            "management_fee": 0.0,
            "entry_fee": 0.0,
            "min_investment": 100,
            "liquidity": 1,
            "features": ["원금 보장", "안정적 이자", "은행 보장"],
            "suitable_for": ["원금 보존자", "안전 추구자", "단기 자금 운용자"]
        },
        
        # 부동산 상품
        {
            "product_id": "RE_001",
            "name": "한국토지신탁 부동산신탁",
            "product_type": ProductType.REAL_ESTATE,
            "issuer": "한국토지신탁",
            "description": "부동산에 투자하여 임대수익과 부동산 가치 상승을 통해 수익을 추구하는 부동산 신탁 상품입니다.",
            "expected_return_min": 4.0,
            "expected_return_max": 12.0,
            "historical_return": 7.8,
            "risk_level": RiskLevel.HIGH,
            "volatility": 35.0,
            "management_fee": 2.0,
            "entry_fee": 1.0,
            "min_investment": 1000,
            "liquidity": 2,
            "features": ["부동산 투자", "임대수익", "인플레이션 대응"],
            "suitable_for": ["장기 투자자", "부동산 투자자", "인플레이션 대응자"]
        },
        
        # 원자재 상품
        {
            "product_id": "COMMODITY_001",
            "name": "KODEX 골드선물",
            "product_type": ProductType.COMMODITY,
            "issuer": "한국투자신탁운용",
            "description": "금 선물에 투자하여 금 가격 변동에 따른 수익을 추구하는 원자재 ETF 상품입니다.",
            "expected_return_min": -5.0,
            "expected_return_max": 20.0,
            "historical_return": 8.2,
            "risk_level": RiskLevel.HIGH,
            "volatility": 40.0,
            "management_fee": 0.8,
            "entry_fee": 0.0,
            "min_investment": 10,
            "liquidity": 4,
            "features": ["인플레이션 대응", "위험 분산", "글로벌 투자"],
            "suitable_for": ["고위험 투자자", "인플레이션 대응자", "포트폴리오 다각화자"]
        }
    ]

def get_financial_knowledge_base() -> List[Dict[str, Any]]:
    """금융 지식 베이스"""
    
    return [
        {
            "title": "주식 투자 기초",
            "content": """
            주식은 기업의 소유권을 나타내는 증권입니다. 주식 투자의 장점은 높은 수익 가능성과 기업 성장에 따른 가치 상승입니다. 
            단점은 시장 변동성과 원금 손실 가능성입니다. 초보자는 분산 투자와 장기 투자 관점이 중요합니다.
            """,
            "category": "investment_basics",
            "tags": ["주식", "투자기초", "분산투자"]
        },
        {
            "title": "ETF 투자 가이드",
            "content": """
            ETF(상장지수펀드)는 특정 지수를 추종하는 상품으로, 개별 주식보다 분산 효과가 있고 수수료가 낮습니다. 
            KOSPI 200, S&P 500 등 주요 지수를 추종하는 ETF가 인기입니다. 초보 투자자에게 적합한 상품입니다.
            """,
            "category": "etf_guide",
            "tags": ["ETF", "지수투자", "분산투자"]
        },
        {
            "title": "펀드 투자 전략",
            "content": """
            펀드는 전문가가 여러 투자자로부터 자금을 모아 다양한 자산에 분산 투자하는 상품입니다. 
            주식형, 채권형, 혼합형 등이 있으며, 투자 성향에 맞는 상품을 선택하는 것이 중요합니다.
            """,
            "category": "fund_strategy",
            "tags": ["펀드", "전문가운용", "분산투자"]
        },
        {
            "title": "채권 투자 이해",
            "content": """
            채권은 기업이나 정부가 자금을 차입할 때 발행하는 차입증서입니다. 
            정기적인 이자 지급과 만기 시 원금 상환이 보장되어 안정적인 투자 상품입니다.
            """,
            "category": "bond_investment",
            "tags": ["채권", "안정투자", "이자수익"]
        },
        {
            "title": "포트폴리오 다각화",
            "content": """
            포트폴리오 다각화는 투자 위험을 줄이는 핵심 전략입니다. 
            주식, 채권, 부동산, 원자재 등 다양한 자산군에 분산 투자하여 
            한 자산의 하락이 전체 포트폴리오에 미치는 영향을 줄일 수 있습니다.
            """,
            "category": "portfolio_diversification",
            "tags": ["포트폴리오", "다각화", "리스크관리"]
        }
    ]
