import requests
from bs4 import BeautifulSoup
from textblob import TextBlob
import googletrans
from googletrans import Translator
import collections
import matplotlib.pyplot as plt




# 사용자 지정 불용어 목록
stop_words = ['and', 'or', 'but', 'so', 'because', 'although', 'while', 'if', 'unless', 'until',
               'a', 'an', 'the', 'in', 'on', 'at', 'by', 'for', 'from', 'to', 'with', 'about', 'between',
               'into', 'through', 'during', 'before', 'after', 'above', 'below', 'over', 'under', 
               'among', 'across', 'behind', 'beside', 'since', 'ago', 'of', 'is', 'it', 'that', 'as', 'are',
               'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves',
               'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves',
               'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'was', 'were', 'be', 'been', 'being',
               'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because',
               'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after',
               'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', "'s"]

# 검색어 설정
keywords = ['전염병', '감염병', '경제']

# 검색 기간 설정
start_date = '20200101'
end_date = '20231031'

# 뉴스 기사 제목과 내용을 저장할 리스트
polarity_list = []
subjectivity_list = []
words_list = []

# 처음 10페이지의 뉴스 기사를 가져오기
for page_number in range(1, 201, 10):
    titles = []  # 기사 제목을 저장할 리스트 초기화
    contents = []  # 기사 내용을 저장할 리스트 초기화
    url = f'https://search.naver.com/search.naver?where=news&sm=tab_jum&query={"+".join(keywords)}&start={page_number}&ds={start_date}&de={end_date}'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 기사 제목과 내용 추출
    titles.extend([title.get_text() for title in soup.find_all('a', {'class': 'news_tit'})])
    contents.extend([content.get_text() for content in soup.find_all('a', {'class': 'api_txt_lines'})])

    # 기사 제목과 내용 합치기
    articles = titles + contents

    # 데이터 전처리
    filtered_articles = [article for article in articles if any(keyword in article for keyword in keywords)]

    translator = Translator()

    for article in filtered_articles:
        # 한글 기사를 영어로 번역
        translated_article = translator.translate(article, src='ko', dest='en').text

        blob = TextBlob(translated_article)
        words = blob.words  # 기사에서 단어 추출
        words = [word.lower() for word in words if word.lower() not in stop_words]  # 사용자 지정 불용어 제거
        words_list.extend(words)  # words_list에 단어 추가
        polarity_list.append(blob.sentiment.polarity)
        subjectivity_list.append(blob.sentiment.subjectivity)

# 결과 출력
print('Words:', words_list)
print('Average Polarity:', round(sum(polarity_list) / len(polarity_list), 2))
print('Average Subjectivity:', round(sum(subjectivity_list) / len(subjectivity_list), 2))
국민감염병인식지수 = round(sum(polarity_list) / len(polarity_list), 2)
print('국민 감염병 인식 지수: ', 국민감염병인식지수)

# 단어의 언급량 계산
word_counts = collections.Counter(words_list)

# 긍정지수 계산
word_polarity = {}
for word in words_list:
    blob = TextBlob(word)
    word_polarity[word] = blob.sentiment.polarity

# 그래프 생성
plt.figure(figsize=(8, 8))  # 정사각형 모형으로 설정

# 점 그래프
plt.scatter(list(word_polarity.values()), [count / len(words_list) for count in word_counts.values()], label='Words')

plt.xlabel('Polarity')
plt.ylabel('Mention Ratio')
plt.xlim(-1, 1)  # x축의 범위를 -1부터 1까지로 설정
plt.legend()

# 단어 표시
for word, (polarity, ratio) in zip(word_counts.keys(), zip(word_polarity.values(), [count / len(words_list) for count in word_counts.values()])):
    plt.annotate(word, (polarity, ratio))

plt.show()

import matplotlib.pyplot as plt
from random import randint

# 단어 빈도수 계산
word_freq = {}
for word in words_list:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

# 그래프 크기 설정
plt.figure(figsize=(8, 6))

# 각 단어에 대해 텍스트 표시
for idx, (word, freq) in enumerate(word_freq.items()):
    # x, y 위치 설정
    x = (idx % 10) * 10
    y = (idx // 10) * 10
    
    # 글자 크기 빈도수에 따라 설정
    font_size = 10 + freq * 5
    
    # 글자 색상 무작위로 설정
    color = (randint(0, 255)/255, randint(0, 255)/255, randint(0, 255)/255)
    
    # 단어 표시
    plt.text(x, y, word, fontsize=font_size, color=color)
    
# x, y 축 표시 안 함
plt.axis('off')

# 그래프 출력
plt.show()

