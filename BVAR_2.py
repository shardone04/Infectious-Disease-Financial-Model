import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.dates as mdates

# 사용자로부터 시작 날짜와 끝 날짜를 입력받기
start_date = input('시작 날짜를 입력하세요(ex. 20XX-XX-XX): ')
end_date = input('끝 날짜를 입력하세요(ex. 20XX-XX-XX): ')

# Yahoo Finance에서 델타항공 주식 가격 데이터 가져오기
stock_data = yf.download('DAL', start=start_date, end=end_date)

# 주식 종가 데이터를 시계열 데이터로 변환
stock_price_data = stock_data['Close']

# 2010년 1월 1일 이후의 데이터만 선택
stock_price_data = stock_price_data.loc[start_date:]

# 데이터를 역순으로 바꾸기
stock_price_data = stock_price_data[::-1]

# SARIMAX 모델 생성
model = SARIMAX(stock_price_data, order=(1, 1, 0), seasonal_order=(1, 1, 0, 5), trend='c')

# 모델 학습
result = model.fit(disp=False)

# 추후 1개월(20영업일)의 예측
forecast = result.forecast(steps=10000)

# 실제 데이터와 예측 데이터를 하나의 데이터프레임으로 결합
data = pd.concat([stock_price_data, forecast], axis=0)

# 그래프 생성
plt.figure(figsize=(10, 6))
plt.plot(data, label='Stock Price')

# 예측의 시작 날짜를 datetime 객체로 변환
start_date_mdates = mdates.datestr2num(str(data.index[-20]))
plt.axvline(x=start_date_mdates, color='r', linestyle='--', label='Prediction Start')

# x축 범위 지정 (2020년 1월 1일부터)
plt.xlim(pd.to_datetime(start_date), data.index[0])


# x축 레이블 포맷 지정
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))

# x축 레이블 간격 조정
plt.gca().xaxis.set_major_locator(mdates.MonthLocator(interval=6))

# x축 레이블 회전
plt.gcf().autofmt_xdate()

plt.xlabel('Date')
plt.ylabel('Stock Price')
plt.title('Delta Air Lines Stock Price Forecast')
plt.legend()
plt.grid(True)
plt.show()


