# views/overview.py
import streamlit as st
import plotly.express as px
from utils.constants import INDICATORS
from utils.data_loader import get_market_data

def show_overview_tab():
    st.subheader("📊 주요 시장 지표 (Real-time Overview)")
    
    # 데이터 로드
    df_indicators = get_market_data(INDICATORS, period="5d")
    
    cols = st.columns(4)
    for i, (name, ticker) in enumerate(INDICATORS.items()):
        col = cols[i % 4]
        try:
            series = df_indicators[ticker].dropna()
            if series.empty: continue
            
            current = series.iloc[-1]
            prev = series.iloc[-2]
            change = current - prev
            pct = (change / prev) * 100
            
            color = "up" if change >= 0 else "down"
            arrow = "▲" if change >= 0 else "▼"
            
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="small-font">{name}</div>
                    <div class="big-font">{current:,.2f}</div>
                    <div class="{color}">{arrow} {pct:.2f}% ({change:+.2f})</div>
                </div>
                """, unsafe_allow_html=True)
                
                # 미니 차트 로직... (생략 시 너무 길어져서 간소화)
                fig = px.line(series, x=series.index, y=series.values)
                fig.update_layout(showlegend=False, margin=dict(l=0,r=0,t=0,b=0), height=50, xaxis_visible=False, yaxis_visible=False)
                fig.update_traces(line_color='#d62728' if change >= 0 else '#1f77b4')
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
                
        except Exception as e:
            col.error(f"Error: {name}")