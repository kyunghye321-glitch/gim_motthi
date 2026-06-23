#QUIZ03)
#당신의 학교에서는 파이썬 코딩 대회를 주최합니다.
#참석률을 높이기 위해 댓글 이벤트를 진행하기로 하였습니다.
#댓글 작성자들 중에 추첨을 통해 1명은 치킨, 3명은 커피 쿠폰을 받게 됩니다.
#추첨 프로그램을 작성하시오.

#조건1) 편의상 댓글은 20명이 작성하였고 아이디는 1~20이라고 가정
#조건2) 댓글 내용과 상관 없이 무작위로 추첨하되 중복 불가
#조건3) random 모듈의 shuffle 과 sample을 활용

#출력 예제)
# -- 당첨자 발표 --
# 치킨 당첨자: 1
# 커피 당첨자: [2, 3, 4]
# -- 축하합니다. --

#활용 예제)
from random import *
first = [1, 2, 3, 4, 5]
print(first)
shuffle(first)
print(first)
print(sample(first, 1))
#----------------------------------------------------------------------
number = range(1, 21)
print(type(number))
number = list(number)
print(number)
shuffle(number)
print(number)
event = sample(number, 4)                     #[sample() — 무작위로 뽑기]
print('-- 당첨자 발표 --')
print('치킨 당첨자: {0}'.format(event[0]))
print('커피 당첨자: {0}'.format(event[1:]))     #[format() — 문자열 서식 지정]
print('-- 축하합니다. --')

#print(f"{name}는 {age}살입니다.")
event = sample(number, 4) 
chicken = '치킨 당첨자: {0}'.format(event[0])
coffee = '커피 당첨자: {0}'.format(event[1:])

print('-- 당첨자 발표 --')
print(f"{chicken}")
print(f"{coffee}")     
print('-- 축하합니다. --')