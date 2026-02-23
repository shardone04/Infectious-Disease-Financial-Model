import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.dates as mdates
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 사용자로부터 시작 날짜와 끝 날짜를 입력받기
start_date = input('시작 날짜를 입력하세요(ex. 20XX-XX-XX): ')
end_date = input('끝 날짜를 입력하세요(ex. 20XX-XX-XX): ')

# Yahoo Finance에서 델타항공 주식 가격 데이터 가져오기
stock_data = yf.download('DAL', start=start_date, end=end_date)

# 주식 종가 데이터를 시계열 데이터로 변환
stock_price_data = stock_data['Close']

# 시작 날짜 이후의 데이터만 선택
stock_price_data = stock_price_data.loc[start_date:]

# 데이터를 역순으로 바꾸기
stock_price_data = stock_price_data[::-1]

# 코로나 감염자 수 데이터를 시계열 데이터로 변환 (예시로 사용한 코드)
covid_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/코로나_일일_확진자_수 .xlsx', index_col='date', parse_dates=True)
covid_data = covid_data.loc[start_date:end_date]

# 주식 데이터와 코로나 데이터를 하나의 데이터프레임으로 결합
data = pd.concat([stock_price_data, covid_data], axis=1)
data.columns = ['stock_price', 'covid_cases']

# NaN 값을 제거
data = data.dropna()

# 두 변수 간의 상관계수 계산
correlation = data['stock_price'].corr(data['covid_cases'])
print('상관계수:', correlation)

# 두 변수 간의 관계 시각화
plt.scatter(data['stock_price'], data['covid_cases'])
plt.xlabel('Stock Price')
plt.ylabel('Covid Cases')
plt.title('Stock Price vs. Covid Cases')
plt.show()

# 데이터를 학습 데이터와 테스트 데이터로 분할
X_train, X_test, y_train, y_test = train_test_split(data['covid_cases'], data['stock_price'], test_size=0.2, random_state=42)

# 선형 회귀 모델 생성
model = LinearRegression()

# 모델 학습
model.fit(X_train.values.reshape(-1, 1), y_train)

# 추후 2달간의 코로나 감염자 수 데이터를 예측 (예시로 사용한 코드)
covid_forecast = covid_data.tail(60).copy()
covid_forecast['covid_cases'] = model.predict(covid_forecast['covid_cases'].values.reshape(-1, 1))

# 주식 가격 예측
stock_forecast = model.predict(covid_forecast['covid_cases'].values.reshape(-1, 1))

# 예측 결과 시각화
plt.plot(data.index, data['stock_price'], label='Actual Stock Price')
plt.plot(covid_forecast.index, stock_forecast, label='Forecast Stock Price')
plt.xlabel('Date')
plt.ylabel('Stock Price')
plt.title('Stock Price Forecast')
plt.legend()
plt.show()

