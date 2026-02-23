import requests
from bs4 import BeautifulSoup
from textblob import TextBlob

# 검색어 설정
keywords = ['전염병', '감염병', '경제']

# 검색 기간 설정
start_date = '20200101'
end_date = '20231031'

# 네이버 뉴스 검색
url = 'https://search.naver.com/search.naver?where=news&sm=tab_jum&query={}'.format('+'.join(keywords))
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# 기사 제목과 내용 추출
titles = [title.get_text() for title in soup.find_all('a', {'class': 'news_tit'})]
contents = [content.get_text() for content in soup.find_all('a', {'class': 'api_txt_lines'})]

# 기사 제목과 내용 합치기
articles = titles + contents

# 데이터 전처리
filtered_articles = [article for article in articles if re.search(r'전염병|감염병|경제', article)]

# 감성어 추출
polarity_list = []
subjectivity_list = []

for article in filtered_articles:
    blob = TextBlob(article)
    polarity_list.append(blob.sentiment.polarity)
    subjectivity_list.append(blob.sentiment.subjectivity)

# 감성어 평균 계산
average_polarity = sum(polarity_list) / len(polarity_list)
average_subjectivity = sum(subjectivity_list) / len(subjectivity_list)

# 결과 출력
print('Average Polarity:', average_polarity)
print('Average Subjectivity:', average_subjectivity)
