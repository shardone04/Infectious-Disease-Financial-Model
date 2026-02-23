def SIR_model(S, I, R, beta, gamma):
    dS = -beta * S * I
    dI = beta * S * I - gamma * I
    dR = gamma * I
    return dS, dI, dR

# 초기 상태 설정
S = 0.99
I = 0.01
R = 0.0
beta = 0.5
gamma = 0.1

timesteps = 20

# 시뮬레이션 실행
susceptible = [S]
infected = [I]
recovered = [R]

# 시뮬레이션을 통해 S, I, R 값을 업데이트하고 저장
for i in range(timesteps):
    dS, dI, dR = SIR_model(S, I, R, beta, gamma)
    S += dS
    I += dI
    R += dR
    susceptible.append(S)
    infected.append(I)
    recovered.append(R)

# 교차점 찾기 - I와 R의 값이 비슷한 시점 찾기
similar_points = []  # 감염자와 회복자 수가 비슷한 시점을 저장할 리스트

# I와 R 값이 거의 같은 시점을 찾아 similar_points 리스트에 저장
for i in range(timesteps):
    if abs(infected[i] - susceptible[i]) < 0.5 and abs(infected[i] - recovered[i]) < 0.1:
        similar_points.append((infected[i], recovered[i]))

# 비슷한 시점의 값 출력
print("감염자와 회복자 수가 비슷한 시점:", similar_points)

try:
    # 사용자로부터 감염자 수 입력 받기
    nowPoint = float(input("현재 감염자 수를 입력하세요: "))

    # 교차점 비교하여 거리두기 권장 여부 판단
    if nowPoint < similar_points[0][0]:  # 첫 번째 교차점 감염자 수 비교
        print("거리두기를 권장합니다.")
    else:
        print("거리두기를 하지 않아도 됩니다.")

except ValueError:
    print("올바른 숫자를 입력하세요.")