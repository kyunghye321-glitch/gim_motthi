#튜플 [내용 변경X, 속도는 리스트보다 빠름]
menu = ('망고', '막내')
print(menu[0])
print(menu[1])

#.add [추가]

name = '망고'
age = 10
hobby = '슬리퍼'
print(name, age, hobby)
(name, age, hobby) = ('망고', 10, '슬리퍼')
print(name, age, hobby)

#SET (집합) [중복X, 순서 없음]
my_set = {1,2,3,3,3}
print(my_set)

cat = {'루이', '망고', '막내'}
fruit = set(['망고', '딸기'])

#교집합
print(cat & fruit)
print(cat.intersection(fruit))

#합집합
print(cat | fruit)
print(cat.union(fruit))

#차집합 [cat에 포함하지만 fruit은 아닌 수식]
print(cat-fruit)
print(cat.difference(fruit))

#집합에 원소 추가
fruit.add('루이')
print(fruit)

#집합에 원소 제거
cat.remove('루이')
print(cat)

#자료구조의 변경
family = {'김태한', '김경현', '임미희'}
print(family, type(family))

family = list(family)
print(family, type(family))

family = tuple(family)
print(family, type(family))

family = set(family)
print(family, type(family))

#if
weather = input('오늘의 날씨는?')        #input: 사용자의 입력을 받는 수식
if weather == '비' or weather == '눈': #조건이 맞다면 아래 명령문을 실행해라
    print('우산')
elif weather == '미세먼지':             #elif: [앞의 조건이 거짓이면, 이 조건을 추가 검사]
    print('마스크')
else:                                 #위의 조건이 모두 안 맞으면 아래 명령문을 실행해라
    print('준비X')

temp = int(input('오늘의 기온은?'))
if 30 < temp:
    print('고온', '외출 자제')
elif 10<=temp and temp<30:
    print('보통', '나들이 추천')
elif 10<= temp <30:
    print('보통', '나들이 추천')
elif 0<= temp and temp <10:
    print('쌀쌀', '일교차 주의')
else:
    print('저온', '외출 자제')