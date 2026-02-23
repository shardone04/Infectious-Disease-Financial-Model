from datetime import date, timedelta

# 시작일, 종료일, 중간고사 및 기말고사 기간 설정
start_date = date(2024, 3, 6)
end_date = date(2024, 6, 3)
midterm_exam_period = [date(2024, 4, 22), date(2024, 4, 26)]
final_exam_period = [date(2024, 6, 17), date(2024, 6, 21)]

# 강의 번호 초기화
econ_math_lecture = 1
stats_lecture = 1

# 강의 계획을 저장할 딕셔너리 초기화
lecture_schedule_updated = {}

# 하루에 경제수학과 통계학 각각 최소 1강씩 듣는 계획
current_date = start_date
while current_date <= end_date and (econ_math_lecture <= 20 or stats_lecture <= 20):
    if not (midterm_exam_period[0] <= current_date <= midterm_exam_period[1]) and not (final_exam_period[0] <= current_date <= final_exam_period[1]):
        if econ_math_lecture <= 20:
            lecture = f"Econ Math Lecture {econ_math_lecture}"
            econ_math_lecture += 1
        else:
            lecture = "Econ Math Completed"
        
        if stats_lecture <= 20:
            lecture += f" & Statistics Lecture {stats_lecture}"
            stats_lecture += 1
        else:
            lecture += " & Statistics Completed"
            
        lecture_schedule_updated[current_date] = lecture

    current_date += timedelta(days=1)

# 결과 출력
for date, lecture in lecture_schedule_updated.items():
    print(f"{date}: {lecture}")
