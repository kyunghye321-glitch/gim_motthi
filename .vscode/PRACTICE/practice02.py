#############연산자###############
#print(1+1) =2 [더하기]             |print(3-2) =1 [빼기]
#print(5*2) =10 [곱하기]            |print(6/3) =2 [나누기]

#print(2**3) :2^3= 8    [2의 3제곱)         |print(pow(4, 2)) :4^2=16 [4의 2승]
#print(5%3)  print(10%3) =1                |print(5//3)     print(10//3) =3
#[5를 3으로 나눈 나머지의 값]                  | (5를 3으로 나눈 몫의 값)

#############숫자 처리 함수###############

#print(abs(-5)) =5 [abs: 절댓값]
#print(max(5, 12)) =12          [5와 12 중 최댓값]                  |print(min(5, 12)) =5         [5와 12 중 최솟값]
#print(round(3.14)) =3          [반올림]                           |print(round(4.99))=5 

#############등호############### 
#print(10> 3) =True                                      |print(10 < 3) =False
#print(4 >= 7) =False           [4는 7보다 크거나 같다]     |print(5 <= 5) =True
#print(3 == 3) =True            [3은 3과 같다]            |print(4 == 2) =False           [4는 2와 같다]
#print(3 + 4 == 7) =True        [3+4는 7과 같다]
#print(1 != 3) =True            [1은 3과 같지 않다]        |print(not (1 != 3)) =False     [3은 1과 같지 않다의 반대]
# [3은 0보다 크고 5보다 작다]
# print((3 > 0) and (3 < 5)) =True                       |print((3 > 0) & (3 < 5)) =True

# [3은 0보다 크거나 5보다 작다]
#print((3 > 0) or (3 > 5)) =True                         |   print((3 > 0) | (3 > 5)) =True
#print(5 > 4 > 3) =True         [3은 4보다 작고 4는 5보다 작다]
#print(5 > 4 > 7) =False        [7은 4보다 작고 4는 5보다 작다]
#print(2 + 3 * 4) =14           [곱하기가 먼저]             |print((2 + 3) * 4) =20        [괄호 안의 연산이 우선 순위]

#number = 2 + 3 * 4         :print(number)       #14
#number = number + 2        :print(number)       #16
#number += 2                :print(number)       #18      [+= 'number = number + 2의 준말']
#number *= 2                :print(number)       #36
#number /= 2                :print(number)       #18
#number -= 2                :print(number)       #16
#number %= 2                :print(number)       #0
#number %= 5                                     #1

#############주석###############
# 한 문장만 주석을 하고 싶을 때~

''' 여러 문장을
이렇게 저렇게 작성을
하고 싶을 때~~~
작음 따옴표 3개~'''

# 문장을 드래그하고 ctrl+ 슬래쉬하면 여러 문장이 한 번에 주석