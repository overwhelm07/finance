import streamlit as st
from utils.constants import CUSTOM_CSS
from views.overview import show_overview_tab
from views.chart_analysis import show_chart_analysis_tab # (직접 파일 생성 필요)
from views.correlation import show_correlation_tab       # (직접 파일 생성 필요)

# 1. 페이지 설정
st.set_page_config(page_title="Global Market Dashboard", layout="wide", page_icon="📈")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# 2. 헤더
col1, col2 = st.columns([0.8, 0.2])
with col1:
    st.title("🌏 Global Market Insight")
with col2:
    if st.button("🔄 새로고침"):
        st.cache_data.clear()
        st.rerun()

# 3. 탭 구성
tab1, tab2, tab3 = st.tabs(["📊 주요 지표", "📈 전문 차트", "🔍 상관관계 분석"])

with tab1:
    show_overview_tab()

with tab2:
    # views/chart_analysis.py에 정의한 함수 호출
    show_chart_analysis_tab() 

with tab3:
    # views/correlation.py에 정의한 함수 호출
    show_correlation_tab()