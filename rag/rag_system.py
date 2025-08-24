import os
import json
from typing import List, Dict, Any
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
import chromadb

class FinancialRAGSystem:
    """금융 상담을 위한 RAG 시스템"""
    
    def __init__(self, openai_api_key: str):
        self.openai_api_key = openai_api_key
        self.embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
        self.llm = ChatOpenAI(
            openai_api_key=openai_api_key,
            model="gpt-4",
            temperature=0.1
        )
        
        # 벡터 데이터베이스 초기화
        self.vector_db = None
        self.documents = []
        
        # 프롬프트 템플릿
        self.consultation_prompt = ChatPromptTemplate.from_template("""
        당신은 전문적인 금융 상담사입니다. 다음 정보를 바탕으로 투자 상담을 제공해주세요.
        
        사용자 프로필:
        - 나이대: {age_group}
        - 자산 규모: {asset_size}
        - 투자 기간: {investment_horizon}년
        - 위험 감수도: {risk_tolerance}
        - 투자 목표: {investment_goal}
        - 투자 경험: {investment_experience}년
        - 금융 지식 수준: {knowledge_level}/5
        
        관련 금융 상품 정보:
        {product_info}
        
        다음 형식으로 답변해주세요:
        
        ## 투자 성향 분석
        [사용자의 투자 성향을 분석]
        
        ## 추천 포트폴리오
        [자산 배분 비율과 추천 상품]
        
        ## 투자 전략
        [구체적인 투자 전략과 방법]
        
        ## 주의사항
        [투자 시 주의해야 할 점들]
        
        ## 다음 단계
        [구체적인 실행 계획]
        """)
        
        self.chain = LLMChain(llm=self.llm, prompt=self.consultation_prompt)
    
    def add_financial_knowledge(self, knowledge_data: List[Dict[str, Any]]):
        """금융 지식 데이터를 RAG 시스템에 추가"""
        
        # 문서 생성
        for item in knowledge_data:
            # 샘플 데이터와 실시간 데이터를 구분하여 처리
            if 'description' in item:
                # 샘플 데이터 (기존)
                content = f"""
                상품명: {item.get('name', '')}
                상품 유형: {item.get('product_type', '')}
                설명: {item.get('description', '')}
                위험도: {item.get('risk_level', '')}
                예상 수익률: {item.get('expected_return_min', '')}% ~ {item.get('expected_return_max', '')}%
                특징: {', '.join(item.get('features', []))}
                적합한 투자자: {', '.join(item.get('suitable_for', []))}
                """
            else:
                # 실시간 데이터 (한국투자증권 API)
                current_price = item.get('current_price', 'N/A')
                change_rate = item.get('change_rate', 'N/A')
                volume = item.get('volume', 'N/A')
                last_updated = item.get('last_updated', 'N/A')
                
                content = f"""
                상품명: {item.get('name', '')}
                상품 유형: {item.get('product_type', '')}
                현재가: {current_price:,}원
                등락률: {change_rate:.2f}%
                거래량: {volume:,}주
                위험도: {item.get('risk_level', '')}
                최종 업데이트: {last_updated}
                """
            
            doc = Document(
                page_content=content,
                metadata={
                    'product_id': item.get('product_id', ''),
                    'product_type': item.get('product_type', ''),
                    'risk_level': item.get('risk_level', ''),
                    'source': 'real_time_data' if 'current_price' in item else 'sample_data',
                    'last_updated': item.get('last_updated', 'N/A')
                }
            )
            self.documents.append(doc)
        
        # 문서를 벡터로 변환하여 저장
        self._create_vector_database()
    
    def update_with_real_time_data(self, real_time_products: List[Dict[str, Any]]):
        """실시간 데이터로 RAG 시스템 업데이트"""
        print("🔄 실시간 데이터로 RAG 시스템 업데이트 중...")
        
        # 기존 실시간 데이터 제거
        self.documents = [doc for doc in self.documents 
                         if doc.metadata.get('source') != 'real_time_data']
        
        # 새로운 실시간 데이터 추가
        self.add_financial_knowledge(real_time_products)
        
        print("✅ 실시간 데이터 업데이트 완료!")
    
    def _create_vector_database(self):
        """벡터 데이터베이스 생성"""
        if not self.documents:
            return
        
        # 문서 분할
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        split_docs = text_splitter.split_documents(self.documents)
        
        # 벡터 데이터베이스 생성
        self.vector_db = Chroma.from_documents(
            documents=split_docs,
            embedding=self.embeddings,
            collection_name="financial_knowledge"
        )
    
    def search_relevant_products(self, query: str, k: int = 5) -> List[Document]:
        """관련 금융 상품 검색"""
        if not self.vector_db:
            return []
        
        results = self.vector_db.similarity_search(query, k=k)
        return results
    
    def get_investment_consultation(self, user_profile: Dict[str, Any]) -> str:
        """투자 상담 제공"""
        
        # 사용자 프로필에 맞는 상품 검색
        search_query = f"""
        {user_profile['age_group']} {user_profile['asset_size']} 
        {user_profile['risk_tolerance']} {user_profile['investment_goal']}
        """
        
        relevant_products = self.search_relevant_products(search_query, k=8)
        
        # 상품 정보 정리
        product_info = ""
        for doc in relevant_products:
            product_info += f"\n{doc.page_content}\n"
        
        # 상담 제공
        response = self.chain.run(
            age_group=user_profile['age_group'],
            asset_size=user_profile['asset_size'],
            investment_horizon=user_profile['investment_horizon'],
            risk_tolerance=user_profile['risk_tolerance'],
            investment_goal=user_profile['investment_goal'],
            investment_experience=user_profile['investment_experience'],
            knowledge_level=user_profile['knowledge_level'],
            product_info=product_info
        )
        
        return response
    
    def get_product_explanation(self, product_type: str) -> str:
        """특정 상품 유형에 대한 설명 제공"""
        
        search_query = f"{product_type} 상품 설명 특징 장단점"
        relevant_docs = self.search_relevant_products(search_query, k=3)
        
        if not relevant_docs:
            return f"{product_type}에 대한 정보를 찾을 수 없습니다."
        
        # 간단한 설명 생성
        explanation_prompt = ChatPromptTemplate.from_template("""
        다음 정보를 바탕으로 {product_type}에 대해 쉽게 설명해주세요:
        
        {product_info}
        
        다음 형식으로 답변해주세요:
        1. {product_type}이란?
        2. 장점
        3. 단점
        4. 누구에게 적합한가?
        5. 투자 시 주의사항
        """)
        
        explanation_chain = LLMChain(llm=self.llm, prompt=explanation_prompt)
        
        product_info = "\n".join([doc.page_content for doc in relevant_docs])
        
        response = explanation_chain.run(
            product_type=product_type,
            product_info=product_info
        )
        
        return response
