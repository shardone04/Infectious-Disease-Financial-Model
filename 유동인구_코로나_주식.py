import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from statsmodels.tsa.statespace.sarimax import SARIMAX
import numpy as np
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
covid_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/코로나_일일_확진자_수 .xlsx', index_col='date', parse_dates=True)
covid_data = covid_data.loc[start_date:end_date]

# 유동인구 데이터를 로드합니다.
flow_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/유동인구2.xlsx')
flow_jongro = flow_data['방문자수']

# 날짜 데이터를 생성합니다.
dates = pd.date_range(start=start_date, end=end_date, freq='D')

# 날짜 범위를 인덱스로 사용하여 Series를 생성합니다.
flow_jongro = pd.Series(flow_jongro.values, index=dates)

# 누락된 데이터 처리
flow_jongro = flow_jongro.dropna()
covid_data = covid_data.dropna()
stock_price_data = stock_price_data.dropna()

# 선형 회귀 모델을 사용하여 주식 가격을 예측합니다.
X = pd.concat([flow_jongro, covid_data['covid_cases']], axis=1)
y = stock_price_data

# 데이터를 학습 데이터와 테스트 데이터로 분할합니다.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 선형 회귀 모델을 생성합니다.
model = LinearRegression()

# 모델을 학습합니다.
model.fit(X_train, y_train)

# 테스트 데이터를 사용하여 주식 가격을 예측합니다.
y_pred = model.predict(X_test)

# 모델의 성능을 평가합니다.
from sklearn.metrics import mean_squared_error
mse = mean_squared_error(y_test, y_pred)
print('Mean Squared Error:', mse)

# 예측 결과를 시각화합니다.
plt.plot(y_test.index, y_test, label='Actual')
plt.plot(y_test.index, y_pred, label='Predicted')
plt.legend()
plt.show()
