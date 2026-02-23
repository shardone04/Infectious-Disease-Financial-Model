import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from statsmodels.tsa.statespace.sarimax import SARIMAX
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


# 유동인구 데이터 로드
flow_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/202001_찐찐완성본.xlsx')
# 출발지와 방문자수만 선택
flow_data = flow_data[['출발지', '방문자수']]

# 코로나 확진자 수 데이터 로드
covid_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/코로나_일일_확진자_수 .xlsx')

# 코로나 데이터에서 2020년 1월의 데이터만 선택
covid_data = covid_data.loc[(covid_data['date'] >= '2020-01-01') & (covid_data['date'] < '2020-02-01')]

# 데이터 결합 (예를 들어, 날짜를 기준으로)
data = pd.merge(flow_data, covid_data, on='날짜')

# 상관계수 계산
correlation = data['방문자수'].corr(data['확진자수'])
print('상관계수:', correlation)

# 시각화
plt.scatter(data['방문자수'], data['확진자수'])
plt.xlabel('방문자수')
plt.ylabel('확진자수')
plt.title('방문자수 vs. 확진자수')
plt.show()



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

# 추후 2달간의 코로나 감염자 수 데이터를 예측 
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

# 거리두기 실행 날짜를 입력받기
distancing_date = input('거리두기 실행 날짜를 입력하세요(ex. 20XX-XX-XX): ')
distancing_date = pd.to_datetime(distancing_date)

# 거리두기 실행 이후 예상 감소율을 입력받기 (0~1 사이의 값)
reduction_rate = float(input('거리두기 실행 후 예상 감소율을 입력하세요(0~1 사이의 값): '))

# 거리두기 실행 여부를 나타내는 exogenous 변수 생성
exog = pd.Series(0, index=covid_data.index)
exog.loc[distancing_date:] = 1

# SARIMAX 모델 생성
model = SARIMAX(covid_data['covid_cases'], exog=exog, order=(1, 1, 0), seasonal_order=(1, 1, 0, 7), trend='c')

# 모델 학습
result = model.fit(disp=False)

# 추후 2달간(60일)의 확진자 수 예측
forecast = result.forecast(steps=60, exog=pd.Series(1, index=pd.date_range(distancing_date, periods=60)))

# 감소율 적용
forecast = forecast * (1 - reduction_rate)

# 예측 결과를 엑셀 파일로 저장
forecast.to_excel('/content/covid_forecast.xlsx')

# 예측 결과 출력
print('예측 결과:')
print(forecast)

# '거리두기 실행 전' 그래프에서 '거리두기 실행일'부터 2달간의 구간을 추출
data_no_lockdown = data['stock_price'].loc[distancing_date: (distancing_date + pd.DateOffset(months=2))]

# 빈 DataFrame 처리
if not data_no_lockdown.empty:
    # 시각화
    plt.figure(figsize=(10, 6))
    plt.plot(data_no_lockdown.index, data_no_lockdown.values, label='No Lockdown - 2 Months')
    plt.xlabel('Date')
    plt.ylabel('Stock Price')
    plt.title('Stock Price Without Lockdown - 2 Months')
    plt.legend()
    plt.show()

    # y축 값의 기준을 설정합니다.
    lockdown_start_value = data_no_lockdown.iloc[0]

    # 적분을 계산합니다.
    integral_no_lockdown = np.trapz(data_no_lockdown.values - lockdown_start_value, dx=1)

    # 기타 처리...

else:
    # 빈 DataFrame일 경우의 처리 코드
    # 예를 들어, 오류 메시지를 출력하거나, 프로그램을 종료하는 등의 처리를 할 수 있습니다.
    print('데이터가 없습니다.')


# '거리두기 실행 후' 그래프를 로드
data_lockdown = pd.read_excel('/content/covid_forecast.xlsx', parse_dates=True)

# 첫 번째 열을 날짜 열로 설정하고 인덱스로 설정
data_lockdown.set_index(data_lockdown.columns[0], inplace=True)
data_lockdown.index = pd.to_datetime(data_lockdown.index)

# 시각화
plt.figure(figsize=(10, 6))
plt.plot(data_lockdown.index, data_lockdown['predicted_mean'], label='Lockdown - 2 Months')
plt.xlabel('Date')
plt.ylabel('Stock Price')
plt.title('Stock Price With Lockdown - 2 Months')
plt.legend()
plt.show()

# 적분을 계산합니다.
integral_lockdown = np.trapz(data_lockdown.values - lockdown_start_value, dx=1)

# 두 적분값을 비교하여 조건에 따라 적절한 문구를 출력합니다.
if (integral_no_lockdown > integral_lockdown).any():
    print('거리두기 권고O')
else:
    print('거리두기 권고X')
