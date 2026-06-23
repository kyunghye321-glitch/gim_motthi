# 🎲 기본 랜덤 이해 (1~15)
from random import *
# random()이 반환하는 값의 범위는 무엇인가?
print(random()) #0.0~1.0 미만의 임의의 값 생성

# randint(1, 10)의 가능한 결과를 모두 쓰시오.
number = range(0, 11)
number = list(number)
shuffle(number)
random = sample(number, 10) 
result = 'list: {0}'.format(random[0:])
print(f'{result}')

#randint = 1 ~ 10
number = range(1, 11)
number = list(number)
print(number)

# 0~1 사이 실수 난수를 5번 출력하시오.
from random import *
# for _ in range(5):
#     print(random() * 2, end=' ')

print(random(),
      random(),
      random(),
      random(),
      random()
      )

# 1~100 사이 정수 난수를 1개 출력하시오. [어떤 수가 나올지 예측할 수 없는 수열을 의미]
from random import *
#print(int(random()*100)+1)
print(randrange(1,101))
print(randint(1,100))

# 10~20 사이 난수를 3개 출력하시오. [random() → 소수, randint() → 정수]
for _ in range(3):
    print(randrange(10, 21), end='  ')

# random()과 randint()의 차이를 설명하시오.
#0.0~1.0 미만의 임의의 값 생성, random() → 0~1 실수
#1~45 이하의 임의의 값 생성, randint(a,b) → a~b 정수

# 1~6 사이 주사위 값을 출력하시오.
dice=list(range(1, 7))
print(dice)
print(randint(1, 6))

# 0~9 사이 숫자 하나를 출력하시오.
print(randint(0, 9))

# -5~5 사이 난수를 출력하시오.
print(randrange(-5, 6))

# 100~200 사이 난수를 10번 출력하시오.
for _ in range(10):
    print(randrange(100,201), end='  ')
    
# 1~3 중 하나를 랜덤으로 출력하시오.
print(int(randrange(1,4)))

# 1~100 중 짝수만 나오게 난수를 만드는 방법을 생각하시오.
print(randrange(2, 101, 2))
number = list(range(2, 101, 2))
print(f'[{number[0]}, {number[1]}, ..., {number[-1]}]')

# 1~100 중 홀수만 나오게 만드는 방법을 생각하시오.
print(randrange(1, 100, 2))
number = [i for i in range(1,101) if i%2==1]
print(f'[{number[0]}, {number[1]}, ..., {number[-1]}]')

# random() 값이 항상 같은가? 이유를 설명하시오.
# 임의 생성, 항상 다름, 이유: 의사난수 (pseudo random)

# randint(1,1)의 결과는 무엇인가?
print(randint(1,1))

#문제 요구를 정확히 읽기: 3개 → 반드시 3번 loop
# “모두 쓰시오” → 출력이 아니라 나열
#randrange / randint 차이 확실히
#randint → 끝 포함
#randrange → 끝 미포함 (step 가능)

# 🎲 리스트 + 랜덤 (16–30)
#(중요) 파이썬의 랜덤뽑기
#1) choice: 리스트에서 1개
#2) sample: 여러 개 (중복 없음)
#3) randrange: 숫자 범위에서 뽑기

from random import *
# 리스트 [1,2,3,4,5]에서 랜덤 요소 하나 뽑기
#print(type(number))
number=[1,2,3,4,5]
print(choice(number)) #리스트에서 아무거나 하나 뽑기

# "apple", "banana", "orange" 중 하나 선택
fruit=['apple', 'banana', 'orange']
print(choice(fruit))

# 0~9 숫자 리스트에서 하나 선택
count=list(range(0, 10))
print(count)
print(choice(count))

# 리스트에서 3개 중복 없이 뽑기
count=list(range(0, 10))
print(sample(count, 3))

#sample vs randrange
#sample = 리스트 기반, randrange = 숫자 기반
#중복 개념 [choice → 중복 가능, sample → 중복 불가]

# 리스트에서 2개 중복 허용으로 뽑기
count=list(range(0, 10))
for _ in range(2):
    print(randrange(0,10), end=' ')    

# 학생 5명 중 랜덤 1명 뽑기
student=list(range(1,6))
print(choice(student))

# 로또 번호 1개 뽑기
lotto=list(range(1, 46))
print(choice(lotto))

# 로또 번호 6개 중복 없이 뽑기
lotto=list(range(1,46))
print(sample(lotto, 6))

# 1~45 사이 숫자 중 하나 선택
number=list(range(1,46))
print(choice(number))

# 1~100 리스트에서 랜덤 5개 선택
num_list=list(range(1,101))
for _ in range(5):
    print(randrange(1, 101), end=' ')

# 리스트를 랜덤하게 섞기
shuffle(num_list)
print(num_list)

# 카드 52장 중 한 장 뽑기 상황 만들기
card=list(range(1,53))
print(choice(card))

# 가위바위보 중 하나 출력
game=['가위', '바위', '보']
print(choice(game))

# 동전 앞/뒤 랜덤 출력
coin=['앞', '뒤']
print(choice(coin))

# 음식 리스트에서 랜덤 메뉴 선택
food=['곱창', '회', '김치찌개', '피자', '치킨']
print(choice(food))

# 🎲 응용 문제 (31–40)
from random import *

# 주사위를 10번 던져 결과 출력
for _ in range(10):
    print(randrange(1, 7), end=' ')

# 주사위 2개를 던져 합 출력
dice1=list(range(1, 7))
print(dice1)
dice2=list(range(1, 7))
print(dice2)
dice1=(randrange(1, 7))
dice2=(randrange(1, 7))
print(dice1, dice2)
print(dice1 + dice2)

# 1~100 사이 숫자 중 3개 뽑고 합 구하기
number=list(range(1, 101))
print(sum(sample(number, 3)))

# 랜덤 숫자 5개 평균 구하기
import statistics
number = list(range(1, 101))
five = sample(number, 5)
print(five)
print(statistics.mean(five))

# 가장 큰 랜덤 숫자 10개 중 찾기
number=sample(range(1, 101), 10)
print(number)
print(max(number))

# 랜덤으로 학생 1등 뽑기
student = ['루이', '망고', '막내', '뽀또', '네코', '쟁이']
print(choice(student))

# 0~100 점수 5개 생성 후 평균 구하기
import statistics
score = list(range(0, 101))
final = sample(score, 5)
print(final)
print(statistics.mean(final))

#V2
score = []
for _ in range(5):
    score.append(randint(0,100))

print(score)
print(sum(score) / len(score))

# 합격(60 이상)/불합격 랜덤 테스트
score = randint(0, 100)
print('점수: ', score)

if score >= 60:
    print("합격")
else:
    print("불합격")

# 1~10 중 3번 뽑아서 같은 숫자 나오면 “당첨” 출력
number = [randint(1,10) for _ in range(3)]
print(number)

if number[0] == number[1] == number[2]:
    print("당첨")
else:
    print("꽝")

# 랜덤으로 비밀번호 숫자 4자리 생성
password = ""
for _ in range(4):
    password += str(randint(0,9))
print(password)

#randint()    # 랜덤 정수           #choice()     # 하나 선택
#sample()     # 여러 개 선택        #sum()        # 합계
#max()        # 최대값              #len()        # 개수
#mean()       # 평균

# 🎲 게임/코딩테스트 스타일 (41–50)
from random import *
# 숫자 맞추기 게임 (1~10 랜덤 + 사용자 입력)

# 1~100 랜덤 숫자 5번 안에 맞추기

# 랜덤으로 몬스터 공격력 생성 (10~50)

# 플레이어 vs 몬스터 전투 한 턴 구현

# 랜덤 확률로 “성공/실패” 출력 (50%)

# 아이템 드랍 시스템 (랜덤 3개 중 1개)

# 가위바위보 게임 자동 실행 10번

# 랜덤으로 팀 A/B 나누기

# 로또 당첨 번호 6개 + 사용자 번호 비교

# 랜덤 점수로 순위 매기기 (5명)