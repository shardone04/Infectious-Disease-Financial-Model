import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

# 코로나 확진자 수 데이터를 엑셀 파일에서 불러오기
covid_data = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/코로나_일일_확진자_수 .xlsx', index_col='date', parse_dates=True)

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
forecast.to_excel('/Users/shardone/Desktop/covid_forecast.xlsx')


# 예측 결과 출력
print('예측 결과:')
print(forecast)
