import requests
import json
import time
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import pandas as pd

class KoreaInvestmentAPIClient:
    """한국투자증권 Open API 클라이언트"""
    
    def __init__(self, api_key: str, api_secret: str, account_number: str = ""):
        self.api_key = api_key
        self.api_secret = api_secret
        self.account_number = account_number
        self.base_url = "https://openapi.koreainvestment.com:9443"
        self.access_token = None
        self.token_expires_at = None
        
        # 주요 상품 코드들
        self.stock_codes = {
            "005930": "삼성전자",
            "000660": "SK하이닉스", 
            "035420": "NAVER",
            "051910": "LG화학",
            "006400": "삼성SDI",
            "207940": "삼성바이오로직스",
            "068270": "셀트리온",
            "323410": "카카오",
            "035720": "카카오",
            "051900": "LG생활건강"
        }
        
        self.etf_codes = {
            "069500": "KODEX 200",
            "229200": "TIGER 코스닥150",
            "233740": "KODEX 코스닥150 레버리지",
            "122630": "KODEX 레버리지",
            "069660": "KODEX 코스닥150",
            "233160": "TIGER 코스닥150",
            "233150": "TIGER 코스닥150",
            "233140": "TIGER 코스닥150",
            "233130": "TIGER 코스닥150",
            "233120": "TIGER 코스닥150"
        }
        
        self.bond_codes = {
            "KR103Y": "국채 3년",
            "KR105Y": "국채 5년", 
            "KR110Y": "국채 10년",
            "KR130Y": "국채 30년"
        }
    
    def get_access_token(self) -> str:
        """액세스 토큰 발급"""
        if (self.access_token and self.token_expires_at and 
            datetime.now() < self.token_expires_at):
            return self.access_token
        
        url = f"{self.base_url}/oauth2/tokenP"
        headers = {
            "content-type": "application/json"
        }
        data = {
            "grant_type": "client_credentials",
            "appkey": self.api_key,
            "appsecret": self.api_secret
        }
        
        try:
            response = requests.post(url, headers=headers, data=json.dumps(data))
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data["access_token"]
            self.token_expires_at = datetime.now() + timedelta(hours=23)
            
            return self.access_token
        except Exception as e:
            print(f"액세스 토큰 발급 실패: {e}")
            return None
    
    def get_stock_price(self, stock_code: str) -> Optional[Dict[str, Any]]:
        """주식 시세 조회"""
        token = self.get_access_token()
        if not token:
            return None
        
        url = f"{self.base_url}/uapi/domestic-stock/v1/quotations/inquire-price"
        headers = {
            "Content-Type": "application/json",
            "authorization": f"Bearer {token}",
            "appKey": self.api_key,
            "appSecret": self.api_secret,
            "tr_id": "FHKST01010100"
        }
        params = {
            "FID_COND_MRKT_DIV_CODE": "J",
            "FID_INPUT_ISCD": stock_code
        }
        
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            data = response.json()
            if data["rt_cd"] == "0":
                output = data["output"]
                return {
                    "product_id": f"STOCK_{stock_code}",
                    "name": self.stock_codes.get(stock_code, f"주식_{stock_code}"),
                    "product_type": "주식",
                    "current_price": float(output["stck_prpr"]),
                    "change_rate": float(output["prdy_vrss"]) / float(output["stck_prpr"]) * 100,
                    "volume": int(output["acml_vol"]),
                    "market_cap": float(output["hts_avls"]),
                    "risk_level": self._calculate_stock_risk(output),
                    "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
        except Exception as e:
            print(f"주식 시세 조회 실패 ({stock_code}): {e}")
        
        return None
    
    def get_etf_price(self, etf_code: str) -> Optional[Dict[str, Any]]:
        """ETF 시세 조회"""
        token = self.get_access_token()
        if not token:
            return None
        
        url = f"{self.base_url}/uapi/domestic-stock/v1/quotations/inquire-price"
        headers = {
            "Content-Type": "application/json",
            "authorization": f"Bearer {token}",
            "appKey": self.api_key,
            "appSecret": self.api_secret,
            "tr_id": "FHKST01010100"
        }
        params = {
            "FID_COND_MRKT_DIV_CODE": "J",
            "FID_INPUT_ISCD": etf_code
        }
        
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            data = response.json()
            if data["rt_cd"] == "0":
                output = data["output"]
                return {
                    "product_id": f"ETF_{etf_code}",
                    "name": self.etf_codes.get(etf_code, f"ETF_{etf_code}"),
                    "product_type": "ETF",
                    "current_price": float(output["stck_prpr"]),
                    "change_rate": float(output["prdy_vrss"]) / float(output["stck_prpr"]) * 100,
                    "volume": int(output["acml_vol"]),
                    "risk_level": self._calculate_etf_risk(output),
                    "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
        except Exception as e:
            print(f"ETF 시세 조회 실패 ({etf_code}): {e}")
        
        return None
    
    def get_bond_price(self, bond_code: str) -> Optional[Dict[str, Any]]:
        """채권 시세 조회 (실제로는 시장 데이터 API 필요)"""
        # 채권은 실시간 시세가 복잡하므로 샘플 데이터 반환
        bond_names = {
            "KR103Y": "국채 3년",
            "KR105Y": "국채 5년",
            "KR110Y": "국채 10년",
            "KR130Y": "국채 30년"
        }
        
        return {
            "product_id": f"BOND_{bond_code}",
            "name": bond_names.get(bond_code, f"채권_{bond_code}"),
            "product_type": "채권",
            "current_price": 100.0,  # 채권은 보통 100 기준
            "yield_rate": 3.5,  # 예상 수익률
            "risk_level": "매우 낮음",
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def get_all_stocks(self) -> List[Dict[str, Any]]:
        """모든 주식 정보 수집"""
        stocks = []
        for code in self.stock_codes.keys():
            stock_data = self.get_stock_price(code)
            if stock_data:
                stocks.append(stock_data)
            time.sleep(0.1)  # API 호출 제한 방지
        return stocks
    
    def get_all_etfs(self) -> List[Dict[str, Any]]:
        """모든 ETF 정보 수집"""
        etfs = []
        for code in self.etf_codes.keys():
            etf_data = self.get_etf_price(code)
            if etf_data:
                etfs.append(etf_data)
            time.sleep(0.1)
        return etfs
    
    def get_all_bonds(self) -> List[Dict[str, Any]]:
        """모든 채권 정보 수집"""
        bonds = []
        for code in self.bond_codes.keys():
            bond_data = self.get_bond_price(code)
            if bond_data:
                bonds.append(bond_data)
        return bonds
    
    def get_all_products(self) -> List[Dict[str, Any]]:
        """모든 금융 상품 정보 수집"""
        all_products = []
        
        print("📊 주식 정보 수집 중...")
        stocks = self.get_all_stocks()
        all_products.extend(stocks)
        
        print("📊 ETF 정보 수집 중...")
        etfs = self.get_all_etfs()
        all_products.extend(etfs)
        
        print("📊 채권 정보 수집 중...")
        bonds = self.get_all_bonds()
        all_products.extend(bonds)
        
        print(f"✅ 총 {len(all_products)}개 상품 정보 수집 완료")
        return all_products
    
    def _calculate_stock_risk(self, output: Dict[str, Any]) -> str:
        """주식 위험도 계산 (변동성 기반)"""
        try:
            # 일일 변동률로 위험도 계산
            change_rate = abs(float(output["prdy_vrss"]) / float(output["stck_prpr"]) * 100)
            
            if change_rate < 2:
                return "낮음"
            elif change_rate < 5:
                return "보통"
            elif change_rate < 10:
                return "높음"
            else:
                return "매우 높음"
        except:
            return "보통"
    
    def _calculate_etf_risk(self, output: Dict[str, Any]) -> str:
        """ETF 위험도 계산"""
        try:
            change_rate = abs(float(output["prdy_vrss"]) / float(output["stck_prpr"]) * 100)
            
            if change_rate < 1.5:
                return "낮음"
            elif change_rate < 3:
                return "보통"
            elif change_rate < 6:
                return "높음"
            else:
                return "매우 높음"
        except:
            return "보통"
