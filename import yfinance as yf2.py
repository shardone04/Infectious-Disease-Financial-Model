import yfinance as yf
import pandas as pd

# Yahoo Finance 주가 데이터 가져오기
ticker_symbol = 'DAL'
stock_data = yf.download(ticker_symbol, start = start='2020-01-01', end='2021-12-31')


# 엑셀 파일 불러오기
covid_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/종로구_확진자_데이터_수정본2.xlsx')