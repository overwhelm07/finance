# utils/data_loader.py
import yfinance as yf
import streamlit as st
import pandas as pd

@st.cache_data(ttl=600)
def get_market_data(tickers, period="1y"):
    """여러 종목의 종가 데이터를 가져옵니다."""
    # 리스트인지 딕셔너리인지 확인하여 처리
    if isinstance(tickers, dict):
        ticker_list = list(tickers.values())
    else:
        ticker_list = tickers
        
    data = yf.download(ticker_list, period=period, progress=False)
    
    if isinstance(data.columns, pd.MultiIndex):
        return data['Close']
    return data

@st.cache_data(ttl=600)
def get_single_stock_history(ticker, period="2y"):
    """단일 종목의 전체 기록(OHLC)을 가져옵니다."""
    return yf.Ticker(ticker).history(period=period)