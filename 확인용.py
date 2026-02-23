import pandas as pd

# '거리두기 실행 후' 그래프를 로드
data_lockdown = pd.read_excel('/Users/shardone/Desktop/covid_forecast.xlsx', parse_dates=True)

# 첫 번째 열을 날짜 열로 설정하고 인덱스로 설정
data_lockdown.set_index(data_lockdown.columns[0], inplace=True)
data_lockdown.index = pd.to_datetime(data_lockdown.index)

# 열 이름 출력
print(data_lockdown.columns)
