# 📘 응용/문제 해결 (41–50)
from math import *
# 반지름 r=5인 원의 넓이를 구하시오 (pi * r^2).
r=5
print(pi*(r**2))

# 반지름 r=10인 원의 둘레를 구하시오 (2*pi*r).
x, r = (2, 10)
print(x*pi*r)

# 빗변이 13이고 한 변이 5인 직각삼각형의 다른 변을 구하시오. [피타고라스: a²(짧은 두 변) + b²(짧은 두 변) = c² 빗뱐(가장 긴 변)]
#다른 변 = sqrt(13² - 5²)
print(sqrt((13**2)-(5**2)))

# factorial(6)을 이용해 6! 값을 구하시오.
print(factorial(6))

# 2의 10제곱을 pow로 구하시오.
print(pow(2, 10))

# log10(100000)을 구하시오.
print(log10(100000))

# sin(pi/6)을 구하시오.
print(sin(pi/6))

# cos(pi/3)을 구하시오.
print(cos(pi/3))

# tan(pi/3)을 구하시오.
print(tan(pi/3))

# 원의 넓이가 78.5일 때 반지름 r을 sqrt와 pi를 이용해 구하시오.
# 넓이 = πr² // r = √(넓이/π)
S=78.5
r = sqrt(S/pi)
print(r)