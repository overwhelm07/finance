import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from utils.constants import INDICATORS
from utils.data_loader import get_single_stock_history

def show_chart_analysis_tab():
    st.subheader("📈 심층 차트 분석")
    
    # --- 컨트롤 패널 ---
    c1, c2, c3 = st.columns([1, 1, 2])
    
    with c1:
        # 기본 지표 + 추가 인기 종목
        option_keys = list(INDICATORS.keys()) + ["🇰🇷 삼성전자 (005930.KS)", "🇺🇸 애플 (AAPL)", "🇺🇸 테슬라 (TSLA)"]
        selected_ticker_name = st.selectbox("분석할 종목 선택", option_keys)
    
    # 선택된 이름에 따라 실제 티커 매핑
    if selected_ticker_name in INDICATORS:
        target_ticker = INDICATORS[selected_ticker_name]
    elif "삼성전자" in selected_ticker_name:
        target_ticker = "005930.KS"
    elif "애플" in selected_ticker_name:
        target_ticker = "AAPL"
    elif "테슬라" in selected_ticker_name:
        target_ticker = "TSLA"
    else:
        target_ticker = "AAPL" # Fallback

    with c2:
        chart_period = st.selectbox("조회 기간", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
        
    # --- 데이터 로드 ---
    df_chart = get_single_stock_history(target_ticker, period=chart_period)
    
    if df_chart.empty:
        st.error("데이터를 불러올 수 없습니다.")
        return

    # --- 차트 시각화 ---
    fig = go.Figure()

    # 1. 캔들스틱 (한국식 색상: 상승=빨강, 하락=파랑)
    fig.add_trace(go.Candlestick(
        x=df_chart.index,
        open=df_chart['Open'],
        high=df_chart['High'],
        low=df_chart['Low'],
        close=df_chart['Close'],
        name='Price',
        increasing_line_color='#d62728', 
        decreasing_line_color='#1f77b4'
    ))
    
    # 2. 이동평균선 (MA) 옵션
    with c3:
        show_ma = st.multiselect("보조지표 추가", ["MA 20 (20일)", "MA 60 (60일)"], default=["MA 20 (20일)"])
    
    if "MA 20 (20일)" in show_ma:
        ma20 = df_chart['Close'].rolling(window=20).mean()
        fig.add_trace(go.Scatter(x=df_chart.index, y=ma20, mode='lines', name='MA 20', line=dict(color='orange', width=1.5)))
        
    if "MA 60 (60일)" in show_ma:
        ma60 = df_chart['Close'].rolling(window=60).mean()
        fig.add_trace(go.Scatter(x=df_chart.index, y=ma60, mode='lines', name='MA 60', line=dict(color='purple', width=1.5)))

    # 레이아웃 설정
    fig.update_layout(
        title=f"{selected_ticker_name} 주가 추이",
        yaxis_title="가격",
        xaxis_rangeslider_visible=False,
        height=600,
        template="plotly_white",
        hovermode="x unified"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # 3. 거래량 차트 (Expander)
    with st.expander("📊 거래량 차트 열기"):
        fig_vol = px.bar(df_chart, x=df_chart.index, y='Volume', title="일별 거래량")
        st.plotly_chart(fig_vol, use_container_width=True)