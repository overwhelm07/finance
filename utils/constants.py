# utils/constants.py

# 주요 지표 딕셔너리
INDICATORS = {
    "🇺🇸 S&P 500": "^GSPC",
    "🇺🇸 Nasdaq": "^IXIC",
    "🇰🇷 KOSPI": "^KS11",
    "🇯🇵 Nikkei 225": "^N225",
    "💵 USD/KRW": "KRW=X",
    "🪙 Bitcoin": "BTC-USD",
    "🛢️ WTI Crude": "CL=F",
    "🏦 US 10Y Bond": "^TNX"
}

# CSS 스타일 정의
CUSTOM_CSS = """
<style>
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 15px;
        margin: 5px;
        text-align: center;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
    }
    .big-font { font-size: 20px !important; font-weight: bold; }
    .small-font { font-size: 14px !important; color: #555; }
    .up { color: #d62728; font-weight: bold; }
    .down { color: #1f77b4; font-weight: bold; }
</style>
"""