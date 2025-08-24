import random
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any
import math

class VirtualMarketDataGenerator:
    """가상 실시간 시장 데이터 생성기 (해커톤 데모용)"""
    
    def __init__(self):
        # 주요 상품들의 기본 정보
        self.products = {
            # 주식
            "005930": {"name": "삼성전자", "base_price": 75000, "volatility": 0.03},
            "000660": {"name": "SK하이닉스", "base_price": 120000, "volatility": 0.04},
            "035420": {"name": "NAVER", "base_price": 200000, "volatility": 0.025},
            "051910": {"name": "LG화학", "base_price": 450000, "volatility": 0.035},
            "006400": {"name": "삼성SDI", "base_price": 380000, "volatility": 0.04},
            "207940": {"name": "삼성바이오로직스", "base_price": 850000, "volatility": 0.045},
            "068270": {"name": "셀트리온", "base_price": 180000, "volatility": 0.05},
            "323410": {"name": "카카오", "base_price": 45000, "volatility": 0.06},
            "035720": {"name": "카카오", "base_price": 45000, "volatility": 0.06},
            "051900": {"name": "LG생활건강", "base_price": 120000, "volatility": 0.025},
            
            # ETF
            "069500": {"name": "KODEX 200", "base_price": 35000, "volatility": 0.02},
            "229200": {"name": "TIGER 코스닥150", "base_price": 12000, "volatility": 0.025},
            "233740": {"name": "KODEX 코스닥150 레버리지", "base_price": 8000, "volatility": 0.06},
            "122630": {"name": "KODEX 레버리지", "base_price": 15000, "volatility": 0.05},
            "069660": {"name": "KODEX 코스닥150", "base_price": 18000, "volatility": 0.03},
            "233160": {"name": "TIGER 코스닥150", "base_price": 11000, "volatility": 0.03},
            "233150": {"name": "TIGER 코스닥150", "base_price": 10500, "volatility": 0.03},
            "233140": {"name": "TIGER 코스닥150", "base_price": 10000, "volatility": 0.03},
            "233130": {"name": "TIGER 코스닥150", "base_price": 9500, "volatility": 0.03},
            "233120": {"name": "TIGER 코스닥150", "base_price": 9000, "volatility": 0.03},
            
            # 채권
            "KR103Y": {"name": "국채 3년", "base_price": 100, "volatility": 0.001, "yield": 3.2},
            "KR105Y": {"name": "국채 5년", "base_price": 100, "volatility": 0.002, "yield": 3.5},
            "KR110Y": {"name": "국채 10년", "base_price": 100, "volatility": 0.003, "yield": 3.8},
            "KR130Y": {"name": "국채 30년", "base_price": 100, "volatility": 0.004, "yield": 4.1}
        }
        
        # 시장 상황 시뮬레이션
        self.market_sentiment = 0.0  # -1.0 (매우 부정적) ~ 1.0 (매우 긍정적)
        self.market_trend = 0.0  # -0.1 (하락) ~ 0.1 (상승)
        self.volatility_multiplier = 1.0  # 시장 변동성 배수
        
        # 시간 기반 시장 변화
        self.last_update = datetime.now()
        self.market_cycle = 0  # 시장 사이클 (0~100)
    
    def update_market_conditions(self):
        """시장 상황 업데이트"""
        now = datetime.now()
        time_diff = (now - self.last_update).total_seconds() / 60  # 분 단위
        
        # 시장 사이클 업데이트 (24시간 주기)
        self.market_cycle = (self.market_cycle + time_diff * 0.1) % 100
        
        # 시장 심리 변화 (사이클 기반)
        cycle_rad = (self.market_cycle / 100) * 2 * math.pi
        self.market_sentiment = math.sin(cycle_rad) * 0.3 + random.uniform(-0.1, 0.1)
        
        # 시장 트렌드 변화
        self.market_trend = math.sin(cycle_rad * 0.5) * 0.05 + random.uniform(-0.02, 0.02)
        
        # 변동성 변화 (장 시작/마감 시간에 높아짐)
        hour = now.hour
        if 9 <= hour <= 10 or 14 <= hour <= 15:  # 장 시작/마감 시간
            self.volatility_multiplier = 1.5
        elif 12 <= hour <= 13:  # 점심 시간
            self.volatility_multiplier = 0.8
        else:
            self.volatility_multiplier = 1.0
        
        self.last_update = now
    
    def generate_price_change(self, base_price: float, volatility: float) -> tuple:
        """가격 변화 생성"""
        # 기본 변동성
        base_change = random.gauss(0, volatility * self.volatility_multiplier)
        
        # 시장 심리 반영
        sentiment_effect = self.market_sentiment * volatility * 0.5
        
        # 시장 트렌드 반영
        trend_effect = self.market_trend * base_price * 0.01
        
        # 뉴스/이벤트 효과 (가끔 큰 변동)
        if random.random() < 0.05:  # 5% 확률로 큰 변동
            event_effect = random.uniform(-0.1, 0.1)
        else:
            event_effect = 0
        
        # 총 변화율 계산
        total_change_rate = base_change + sentiment_effect + event_effect
        
        # 가격 변화량
        price_change = base_price * total_change_rate
        new_price = base_price + price_change + trend_effect
        
        # 최소 가격 보장
        new_price = max(new_price, base_price * 0.5)
        
        return new_price, total_change_rate * 100
    
    def get_stock_data(self, stock_code: str) -> Dict[str, Any]:
        """주식 데이터 생성"""
        if stock_code not in self.products:
            return None
        
        product = self.products[stock_code]
        base_price = product["base_price"]
        volatility = product["volatility"]
        
        # 시장 상황 업데이트
        self.update_market_conditions()
        
        # 가격 생성
        current_price, change_rate = self.generate_price_change(base_price, volatility)
        
        # 거래량 생성 (가격 변동이 클수록 거래량 증가)
        base_volume = random.randint(100000, 1000000)
        volume_multiplier = 1 + abs(change_rate) * 0.1
        volume = int(base_volume * volume_multiplier)
        
        # 시가총액 (가격 기반)
        market_cap = current_price * random.randint(1000000, 10000000)
        
        # 위험도 계산
        risk_level = self._calculate_risk_level(abs(change_rate), volatility)
        
        return {
            "product_id": f"STOCK_{stock_code}",
            "name": product["name"],
            "product_type": "주식",
            "current_price": round(current_price, -1),  # 10원 단위로 반올림
            "change_rate": round(change_rate, 2),
            "volume": volume,
            "market_cap": round(market_cap, -6),  # 100만원 단위로 반올림
            "risk_level": risk_level,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "data_source": "가상 실시간 데이터"
        }
    
    def get_etf_data(self, etf_code: str) -> Dict[str, Any]:
        """ETF 데이터 생성"""
        if etf_code not in self.products:
            return None
        
        product = self.products[etf_code]
        base_price = product["base_price"]
        volatility = product["volatility"]
        
        # 시장 상황 업데이트
        self.update_market_conditions()
        
        # 가격 생성 (ETF는 주식보다 변동성이 낮음)
        current_price, change_rate = self.generate_price_change(base_price, volatility * 0.8)
        
        # 거래량
        volume = random.randint(50000, 500000)
        
        # 위험도 계산
        risk_level = self._calculate_risk_level(abs(change_rate), volatility)
        
        return {
            "product_id": f"ETF_{etf_code}",
            "name": product["name"],
            "product_type": "ETF",
            "current_price": round(current_price, -1),
            "change_rate": round(change_rate, 2),
            "volume": volume,
            "risk_level": risk_level,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "data_source": "가상 실시간 데이터"
        }
    
    def get_bond_data(self, bond_code: str) -> Dict[str, Any]:
        """채권 데이터 생성"""
        if bond_code not in self.products:
            return None
        
        product = self.products[bond_code]
        base_price = product["base_price"]
        volatility = product["volatility"]
        base_yield = product["yield"]
        
        # 시장 상황 업데이트
        self.update_market_conditions()
        
        # 채권 가격은 수익률과 반비례
        yield_change = random.gauss(0, 0.1)  # 수익률 변화
        new_yield = base_yield + yield_change
        
        # 가격 변화 (수익률 상승 시 가격 하락)
        price_change_rate = -yield_change * 0.1
        current_price = base_price * (1 + price_change_rate)
        
        # 위험도 (채권은 기본적으로 낮음)
        risk_level = "매우 낮음" if abs(yield_change) < 0.05 else "낮음"
        
        return {
            "product_id": f"BOND_{bond_code}",
            "name": product["name"],
            "product_type": "채권",
            "current_price": round(current_price, 2),
            "yield_rate": round(new_yield, 2),
            "risk_level": risk_level,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "data_source": "가상 실시간 데이터"
        }
    
    def get_all_stocks(self) -> List[Dict[str, Any]]:
        """모든 주식 데이터 생성"""
        stocks = []
        stock_codes = [code for code in self.products.keys() 
                      if not code.startswith('KR')]  # 채권 제외
        
        for code in stock_codes[:10]:  # 상위 10개만
            stock_data = self.get_stock_data(code)
            if stock_data:
                stocks.append(stock_data)
            time.sleep(0.01)  # 자연스러운 시간 간격
        
        return stocks
    
    def get_all_etfs(self) -> List[Dict[str, Any]]:
        """모든 ETF 데이터 생성"""
        etfs = []
        etf_codes = [code for code in self.products.keys() 
                    if code.startswith('06') or code.startswith('22') or code.startswith('23')]
        
        for code in etf_codes[:10]:
            etf_data = self.get_etf_data(code)
            if etf_data:
                etfs.append(etf_data)
            time.sleep(0.01)
        
        return etfs
    
    def get_all_bonds(self) -> List[Dict[str, Any]]:
        """모든 채권 데이터 생성"""
        bonds = []
        bond_codes = [code for code in self.products.keys() if code.startswith('KR')]
        
        for code in bond_codes:
            bond_data = self.get_bond_data(code)
            if bond_data:
                bonds.append(bond_data)
        
        return bonds
    
    def get_all_products(self) -> List[Dict[str, Any]]:
        """모든 금융 상품 데이터 생성"""
        all_products = []
        
        print("📊 가상 주식 데이터 생성 중...")
        stocks = self.get_all_stocks()
        all_products.extend(stocks)
        
        print("📊 가상 ETF 데이터 생성 중...")
        etfs = self.get_all_etfs()
        all_products.extend(etfs)
        
        print("📊 가상 채권 데이터 생성 중...")
        bonds = self.get_all_bonds()
        all_products.extend(bonds)
        
        print(f"✅ 총 {len(all_products)}개 가상 상품 데이터 생성 완료")
        return all_products
    
    def _calculate_risk_level(self, change_rate: float, volatility: float) -> str:
        """위험도 계산"""
        risk_score = change_rate + volatility * 100
        
        if risk_score < 2:
            return "낮음"
        elif risk_score < 5:
            return "보통"
        elif risk_score < 10:
            return "높음"
        else:
            return "매우 높음"
    
    def get_market_summary(self) -> Dict[str, Any]:
        """시장 요약 정보"""
        self.update_market_conditions()
        
        return {
            "market_sentiment": round(self.market_sentiment, 3),
            "market_trend": round(self.market_trend, 4),
            "volatility_multiplier": round(self.volatility_multiplier, 2),
            "market_cycle": round(self.market_cycle, 1),
            "last_update": self.last_update.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "가상 시장 운영 중"
        }
