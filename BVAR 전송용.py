import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.dates as mdates

# 날짜별 경제성장률 데이터를 시계열 데이터로 변환
date_rng = pd.date_range(start='2010-01-01', end='2023-01-01', freq='Y')
growth_rate_data = pd.Series([6.8, 3.7, 2.4, 3.2, 3.2, 2.8, 2.9, 3.2, 2.9, 2.2, -0.7, 4.3, 2.6], index=date_rng)

# SARIMAX 모델 생성
model = SARIMAX(growth_rate_data, order=(1, 0, 0), trend='c')

# 모델 학습
result = model.fit(disp=False)

# 추후 2년(8분기)의 예측 (20년~23년)
forecast = result.get_prediction(start='2023-01-01', end='2030-12-31')

# 실제 데이터와 예측 데이터를 하나의 데이터프레임으로 결합
data = pd.concat([growth_rate_data, forecast.predicted_mean], axis=0)

# 그래프 생성
plt.figure(figsize=(10, 6))
plt.plot(data, label='Growth Rate')

# 날짜를 datetime 객체로 변환
start_date = mdates.datestr2num('2023-01-01')
plt.axvline(x=start_date, color='r', linestyle='--', label='Prediction Start')

plt.xlabel('Date')
plt.ylabel('Growth Rate')
plt.title('Economic Growth Rate Forecast')
plt.legend()
plt.grid(True)
plt.show()
