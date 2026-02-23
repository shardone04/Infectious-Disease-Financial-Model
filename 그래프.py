import pandas as pd
import matplotlib.pyplot as plt
plt.rc('font', family='AppleGothic')

# 파일 경로를 확인하고 파일을 읽어옵니다
df = pd.read_excel('/Users/shardone/Desktop/SW/감염병 대응 모델 공모전/202001_찐찐완성본.xlsx')

# 데이터프레임의 내용 확인
print(df.head())  # 데이터프레임의 처음 5개 행 출력

# 막대 그래프 생성
plt.bar(df['출발지'], df['방문자수'])
plt.xlabel('출발지')
plt.ylabel('방문자수') # 단위 == 100명
plt.title('Bar Plot of 방문자수 per 출발지')
plt.xticks(rotation=90)  # x축 레이블을 90도 회전하여 겹침 방지
plt.tight_layout()  # 그래프 요소들이 잘리지 않도록 자동 조정
plt.show()
