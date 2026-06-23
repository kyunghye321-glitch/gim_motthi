from math import * #math 라이브러리 안의 모든 것을 이용하겠다
#print(floor(4.99)) =4          [내림]          |print(ceil(3.14)) =4           [올림]
#print(sqrt(16)) =4             [제곱근]

############랜덤 함수 공부############
from random import * #random 라이브러리 안의 모든 것을 이용하겠다
print(random()) #0.0~1.0 미만의 임의의 값 생성
print(random() * 10) # 0.0~10.0 미만의 임의의 값 생성(실수)
print(int(random() * 10)) #0~10 미만의 임의의 값 생성(정수)
print(int(random() * 10) + 1) #1~10 이하의 임의의 값 생성(정수)

#LOTTO
from random import * #random 라이브러리 안의 모든 것을 이용하겠다
print(int(random() * 45) + 1) #1~45 이하의 임의의 값 생성
print(randrange(1, 46)) #1~45 이하의 임의의 값 생성
print(randint(1, 45)) #1~45 이하의 임의의 값 생성

from random import randrange #random 라이브러리 안의 randrange 함수만 이용

# 한 번 호출할 때마다 숫자 1개 생성
print(randrange(1, 46))

# 한 줄에 6번 쓰기
print(
    randrange(1, 46),
    randrange(1, 46),
    randrange(1, 46),
    randrange(1, 46),
    randrange(1, 46),
    randrange(1, 46),
)

# 반복문 사용
for _ in range(6):
    print(randrange(1, 46))
# for(반복문) _(반복할 때마다 바뀌는 숫자(0, 1, 2, 3, 4, 5)를 무시하겠다) range(0~5: 총 6번)
# = 6번 반복하면서 랜덤 숫자를 하나씩 출력

# 한 줄에 출력
for _ in range(6):
    print(randrange(1, 6), end=' ')
# end: 출력 끝을 어떻게 할지 정하는 옵션
# end = '/n' (줄바꿈) | end = ' ' (공백)
# = 6번의 랜덤 숫자를 출력하는데 줄바꿈하지 말고 한 줄로 붙여서 출력

# 리스트로 만들기 (LIST: 여러 개의 값을 하나로 묶은 상자)
numbers = [randrange(1, 46) for _ in range(6)] #대괄호의 역할: 리스트(list)로 만들어 주는 것
print(numbers)
# 1부터 45 사이의 랜덤 숫자를 6개 만들어서 리스트로 저장

# 문자열 공부
sentence = '나는 김경혜입니다.'
print(sentence)
sentence2 = "파이썬은 아직 어려워요"
print(sentence2)
sentence3 = """
나는 김경혜고,
파이썬은 아직 어려워요
"""
print(sentence3)

# 슬라이싱 [정보 중에서 필요한 만큼 잘라 사용]
jumin = "940321-1234567"

print("성별 : " + jumin[7])
print("연 : " + jumin[0:2]) # :[n째 부터 n번 째까지 | 끝 자리를 잡을 때는 목표하는 숫자보다 +1]
print("월 : " + jumin[2:4])
print("일 : " + jumin[4:6])

print("생년월일 : " + jumin[:6]) # 처음(9)부터 6번 째(1)까지
print("뒤 7자리 : " + jumin[7:]) # 7번 째(1)부터 끝(7)까지
print("뒤 7자리(역순) : " + jumin[-7:]) # 역순으로 숫자 카운팅(뒤애서 7번 째부터 끝까지)