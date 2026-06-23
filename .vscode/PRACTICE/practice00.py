# 숫자 자료형 공부
print(5) #5
print(-10) #-10
print(3.14) #3.14
print(1000) #1000
print(5 + 3) #8
print(2*8) #16
print(3*(3+1)) #12
# 문자열 자료형 공부
print('풍선') #풍선
print("나비") #나비
print("ㅋ"*9) #ㅋㅋㅋㅋㅋㅋㅋㅋㅋ

# 분리안 자료형 공부
# 참 / 거짓
print(5 > 10) #False
print(5 < 10) #True 
print(not (5 > 10)) #true

#변수 공부
# 애완동물을 소개해 주세요~
animal = "고양이"
name = "망고"
age = 10
like = "슬리퍼"
is_adult = age >=10

print("우리집 " + animal + "의 이름은 " + name +"예요") #우리집 고양이의 이름은 망고예요
print(name + "는 " + str(age) + "살이고, " + like + "를 좋아해요") #망고는 10살이고 슬리퍼를 좋아해요
print(name + "는 어른일까요? " + str(is_adult)) #망고는 어른일까요? #True

print("우리집, ", animal, "의 이름은 ", name, "예요") #우리집 고양이의 이름은 망고예요
print(name, "는 " ,age, "살이고, ", like, "를 좋아해요") #망고는 10살이고 슬리퍼를 좋아해요
print(name, "는 어른일까요? ", str(is_adult)) #망고는 어른일까요? #True