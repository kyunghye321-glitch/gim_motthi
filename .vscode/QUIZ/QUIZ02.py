###math 모듈의 모든 함수/상수 사용###

from math import *
# sqrt(49)의 값을 출력하시오[sqrt = 제곱근 (루트)]                                        print(sqrt(49))
# sqrt(2)를 소수점 4자리까지 출력하시오.
#V1                     num=sqrt(2)//print(sqrt(2))//print(f"{num:.4f}")
#V2[print(round(sqrt(2), 4))]
#sqrt(2)//print(round(sqrt(2), 4))
# ceil(3.1)의 결과를 구하시오[ceil = 올림]                                              print(ceil(3.1))
# floor(3.9)의 결과를 구하시오[floor = 내림]                                            print(floor(3.9))
# fabs(-7)의 결과를 구하시오[fabs = 절댓값(무조건 양수)]                                  print(fabs(-7))
# pow(2, 5)의 결과를 구하시오[pow(제곱): 2^5]                                           print(pow(2,5))
# pi 값을 출력하시오[pi: 원주율 상수]                                                    print(pi)
# e 값을 출력하시오[e: 자연상수]                                                         print(e)
# factorial(5)를 구하시오[팩토리얼: 곱하기를 계속하는 것 <5! = 5 × 4 × 3 × 2 × 1>]          print(factorial(5))
# factorial(0)의 결과를 구하시오[0! = ??? (여기서 멈춤)]                                  print(factorial(0))
# sqrt(144)를 구하시오.                                                                print(sqrt(144))
# log(1)의 결과를 구하시오[log(1) = 항상0]                                              print(log(1))
#print(log(1)) = <<in(1) =?>> // log: 거꾸로 찾는 것 (몇 번을 곱해야 1이 되냐)
# log(e)의 결과를 구하시오[e를 만들려면 몇 번 곱해야 해?]                                   print(log(e))

#e는 2.718...라는 숫자 = [e1 = e]
#ln(e)=1은 그 숫자를 만들기 위해 필요한 지수가 1
#로그는 ‘값’이 아니라 ‘과정’을 묻는다

# log10(1000)을 구하시오[10을 몇 번 곱해야 1000이 되냐]                                  print(log10(1000))
# sin(0)의 값을 구하시오[sin = y: 위/아래의 값]                                         print(sin(0))

# 📘 삼각함수 (16–30) [파이썬의 [sin, cos, tan]은 <<라디안(rad)>> 기준]  <<살려주세요>>
from math import *
# cos(0)을 구하시오[cos는 가로(x), sin은 세로(y)]                                       print(cos(0))
# tan(0)을 구하시오.[sin=0, cos=1 → 0/1=0]                                            print(tan(0))
# sin(pi/2)을 구하시오                                                               print(sin(pi/2))
# cos(pi)를 구하시오[pi=180, 180=함수의 왼쪽=-1]                                       print(cos(pi))
# tan(pi/4)를 구하시오. =1                                                           print(tan(pi/4)) 
# degrees(pi) 값을 구하시오. [0°, 90°, 180°, 360°] =180                              print(degrees(pi))
# radians(180) 값을 구하시오. [180°=π, 90°=π/2, 360°=2π] =π                          print(radians(180))
# sin(radians(30)) 값을 구하시오. 0.5                                                print(sin(radians(30)))
# cos(radians(60)) 값을 구하시오. =0.5                                               print(cos(radians(60)))
# tan(radians(45)) 값을 구하시오. =1                                                 print(tan(radians(45)))
# sin, cos, tan 값을 각각 0도에서 출력하시오.
print(sin(0))
print(cos(0))
print(tan(0))

# 90도(degrees)에서 sin 값을 구하시오. [degree가 아니라 radian을 받음]                   print(sin(radians(90)))
# 180도에서 cos 값을 구하시오. [180도를 라디안으로 바꿔서 넣어라]                          print(cos(radians(180)))
# 270도에서 sin 값을 구하시오.                                                        print(sin(radians(270)))
# 360도에서 cos 값을 구하시오.                                                        print(cos(radians(360)))

#radians(각도): 도 → 라디안(계산용)
#degrees(라디안): 라디안 → 도(읽기용) [라디안을 사람용 각도로 보기]

#radians = 컴퓨터 언어 (파이썬이 이해하는 언어)
#degrees = 사람 언어 (우리가 보는 각도)

# 📘 로그/지수 (31–40)
from math import *
# log2(8)을 구하시오 [제곱으로] =3                                                    print(log2(8))
# log10(1)을 구하시오. =0                                                           print(log10(1))
# exp(1)을 구하시오. [exp → e^x: e를 1제곱 했을 때 얼마 나오냐]                         print(exp(1))
# exp(2)를 구하시오.                                                                print(exp(2))
# log(e**2)를 구하시오. [log: 거꾸로 보는 함수] =2                                     print(log(e**2))
# log(100, 10)을 구하시오.[10을 몇 번 제곱해야 100이 돼?]                                print(log(100, 10))
# pow(e, 2)를 구하시오. [= print(exp(2))]                                           print(pow(e, 2))
# sqrt(exp(2)) 값을 구하시오. [루트는 제곱의 반대]                                      print(sqrt(exp(2)))
# log(8, 2)를 구하시오. =3                                                          print(log(8,2))
# log(27, 3)을 구하시오. =3                                                         print(log(27, 3))