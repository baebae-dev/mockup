import requests
from bs4 import BeautifulSoup
import time
from typing import List, Dict, Any, Optional
from datetime import datetime
import re

class WebScraper:
    """웹 스크래핑을 통한 금융 데이터 수집 (데모용)"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def get_naver_stock_price(self, stock_code: str) -> Optional[Dict[str, Any]]:
        """네이버 금융에서 주식 시세 조회"""
        try:
            url = f"https://finance.naver.com/item/main.naver?code={stock_code}"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # 주식명 추출
            stock_name = soup.find('div', class_='wrap_company').find('h2', class_='wrap_company').text.strip()
            
            # 현재가 추출
            price_element = soup.find('div', class_='today').find('p', class_='no_today').find('span', class_='blind')
            if price_element:
                current_price = int(price_element.text.replace(',', ''))
            else:
                current_price = 0
            
            # 등락률 추출
            change_element = soup.find('div', class_='today').find('p', class_='no_exday').find('span', class_='blind')
            if change_element:
                change_text = change_element.text
                change_rate = float(change_text.replace('%', ''))
            else:
                change_rate = 0.0
            
            # 거래량 추출
            volume_element = soup.find('table', class_='type2').find_all('tr')[1].find_all('td')[3]
            if volume_element:
                volume_text = volume_element.text.strip().replace(',', '')
                volume = int(volume_text) if volume_text.isdigit() else 0
            else:
                volume = 0
            
            # 위험도 계산 (등락률 기반)
            risk_level = self._calculate_risk_level(abs(change_rate))
            
            return {
                "product_id": f"STOCK_{stock_code}",
                "name": stock_name,
                "product_type": "주식",
                "current_price": current_price,
                "change_rate": change_rate,
                "volume": volume,
                "risk_level": risk_level,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data_source": "네이버 금융 스크래핑"
            }
            
        except Exception as e:
            print(f"네이버 금융 스크래핑 실패 ({stock_code}): {e}")
            return None
    
    def get_daum_stock_price(self, stock_code: str) -> Optional[Dict[str, Any]]:
        """다음 금융에서 주식 시세 조회 (백업)"""
        try:
            url = f"https://finance.daum.net/quotes/A{stock_code}"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # 주식명 추출
            stock_name_element = soup.find('span', class_='name')
            stock_name = stock_name_element.text.strip() if stock_name_element else f"주식_{stock_code}"
            
            # 현재가 추출
            price_element = soup.find('span', class_='price')
            if price_element:
                current_price = int(price_element.text.replace(',', ''))
            else:
                current_price = 0
            
            # 등락률 추출
            change_element = soup.find('span', class_='change')
            if change_element:
                change_text = change_element.text
                change_rate = float(change_text.replace('%', ''))
            else:
                change_rate = 0.0
            
            # 위험도 계산
            risk_level = self._calculate_risk_level(abs(change_rate))
            
            return {
                "product_id": f"STOCK_{stock_code}",
                "name": stock_name,
                "product_type": "주식",
                "current_price": current_price,
                "change_rate": change_rate,
                "volume": 0,  # 다음 금융에서는 거래량 정보를 쉽게 가져올 수 없음
                "risk_level": risk_level,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data_source": "다음 금융 스크래핑"
            }
            
        except Exception as e:
            print(f"다음 금융 스크래핑 실패 ({stock_code}): {e}")
            return None
    
    def get_major_stocks(self) -> List[Dict[str, Any]]:
        """주요 주식들의 시세 정보 수집"""
        major_stocks = [
            "005930",  # 삼성전자
            "000660",  # SK하이닉스
            "035420",  # NAVER
            "051910",  # LG화학
            "006400",  # 삼성SDI
        ]
        
        stocks = []
        for code in major_stocks:
            # 네이버 금융에서 먼저 시도
            stock_data = self.get_naver_stock_price(code)
            
            # 실패 시 다음 금융에서 시도
            if not stock_data:
                stock_data = self.get_daum_stock_price(code)
            
            if stock_data:
                stocks.append(stock_data)
            
            # 요청 간격 조절 (서버 부하 방지)
            time.sleep(1)
        
        return stocks
    
    def get_kospi_index(self) -> Optional[Dict[str, Any]]:
        """KOSPI 지수 정보"""
        try:
            url = "https://finance.naver.com/sise/sise_index.naver?code=KOSPI"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # KOSPI 지수 추출
            index_element = soup.find('span', class_='num')
            if index_element:
                kospi_index = float(index_element.text.replace(',', ''))
            else:
                kospi_index = 0
            
            # 등락률 추출
            change_element = soup.find('span', class_='num2')
            if change_element:
                change_text = change_element.text
                change_rate = float(change_text.replace('%', ''))
            else:
                change_rate = 0.0
            
            return {
                "index_name": "KOSPI",
                "current_value": kospi_index,
                "change_rate": change_rate,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            print(f"KOSPI 지수 스크래핑 실패: {e}")
            return None
    
    def get_kosdaq_index(self) -> Optional[Dict[str, Any]]:
        """KOSDAQ 지수 정보"""
        try:
            url = "https://finance.naver.com/sise/sise_index.naver?code=KOSDAQ"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # KOSDAQ 지수 추출
            index_element = soup.find('span', class_='num')
            if index_element:
                kosdaq_index = float(index_element.text.replace(',', ''))
            else:
                kosdaq_index = 0
            
            # 등락률 추출
            change_element = soup.find('span', class_='num2')
            if change_element:
                change_text = change_element.text
                change_rate = float(change_element.text.replace('%', ''))
            else:
                change_rate = 0.0
            
            return {
                "index_name": "KOSDAQ",
                "current_value": kosdaq_index,
                "change_rate": change_rate,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            print(f"KOSDAQ 지수 스크래핑 실패: {e}")
            return None
    
    def get_market_overview(self) -> Dict[str, Any]:
        """시장 전반적인 상황 요약"""
        overview = {
            "kospi": self.get_kospi_index(),
            "kosdaq": self.get_kosdaq_index(),
            "major_stocks": self.get_major_stocks(),
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return overview
    
    def _calculate_risk_level(self, change_rate: float) -> str:
        """등락률 기반 위험도 계산"""
        if change_rate < 2:
            return "낮음"
        elif change_rate < 5:
            return "보통"
        elif change_rate < 10:
            return "높음"
        else:
            return "매우 높음"
