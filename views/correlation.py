import streamlit as st
import plotly.express as px
import pandas as pd
from utils.constants import INDICATORS
from utils.data_loader import get_market_data

def show_correlation_tab():
    # --- 섹션 1: 상관관계 히트맵 ---
    st.subheader("🔍 자산 간 상관관계 분석 (Correlation)")
    st.caption("1.0에 가까울수록 같이 움직이고, -1.0에 가까울수록 반대로 움직입니다.")
    
    # 비교할 자산군 확장 (기본 지표 + 추가 자산)
    compare_tickers = INDICATORS.copy()
    compare_tickers.update({
        "🍎 Apple": "AAPL",
        "📱 Samsung": "005930.KS",
        "🥇 Gold": "GC=F"
    })
    
    # 1년치 데이터 로드
    df_corr = get_market_data(compare_tickers, period="1y")
    
    if not df_corr.empty:
        # 상관계수 계산
        correlation_matrix = df_corr.corr()
        
        # 히트맵 그리기
        fig_corr = px.imshow(
            correlation_matrix, 
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r", # 빨강-파랑 (Red=양의상관)
            title="시장 지표 상관관계 히트맵 (최근 1년)"
        )
        st.plotly_chart(fig_corr, use_container_width=True)
    else:
        st.warning("상관관계 분석을 위한 데이터를 불러올 수 없습니다.")

    st.divider()

    # --- 섹션 2: 수익률 비교 ---
    st.subheader("🏁 자산별 수익률 비교 (Rebased to 100)")
    st.caption("1년 전 오늘, 모든 자산에 100원을 투자했다면 지금 얼마일까요?")
    
    # 멀티셀렉트박스 생성
    comp_list = st.multiselect(
        "비교할 자산 선택", 
        list(compare_tickers.keys()), 
        default=["🇺🇸 S&P 500", "🇰🇷 KOSPI", "💵 USD/KRW"]
    )
    
    if comp_list:
        # 선택된 자산들만 추출
        selected_tickers = {k: compare_tickers[k] for k in comp_list}
        df_comp = get_market_data(selected_tickers, period="1y")
        
        if not df_comp.empty:
            # 정규화 (첫 날 가격을 기준으로 100으로 환산)
            # 수식: (현재가 / 시작가) * 100
            df_normalized = df_comp / df_comp.iloc[0] * 100
            
            fig_norm = px.line(
                df_normalized, 
                title="자산별 누적 수익률 비교 추이",
                labels={"value": "수익률 지수 (시작=100)", "variable": "자산명"}
            )
            st.plotly_chart(fig_norm, use_container_width=True)
    else:
        st.info("비교할 자산을 하나 이상 선택해주세요.")