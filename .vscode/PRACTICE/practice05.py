# QUIZ02) 사이트별로 비밀번호를 만들어 주는 프로그램을 작성하시오

# 예) http://naver.com
# 규칙1) http:// 부분은 제외 => naver.com
# 규칙2) 처음 만나는 점(.) 이후 부분은 제외 => naver
# 규칙3) 남은 글자 중 처음 세자리 + 글자 갯수 + 글자 내 'e' 갯수 + "!"로 구성
#                    (nav)       (5)           (1)           (1)
#예) 생성된 비밀번호: nav51!

#VER1
URL = "http://naver.com"
글자갯수 = (len(URL[7:12]))
print(글자갯수)
print("글자갯수: " + URL[7:12])
print("세자리: " + URL[7:10])
print(URL.count('e'))

length = (len(URL[7:12]))
number = (URL[7:10])
counting = (URL.count('e'))
print(f"생성된 비밀번호: {number}{length}{counting}!")

#VER2
print("생성된 비밀번호: {0}{1}{2}!".format("nav", "5", "1"))

# 모범 답안
URL = "http://naver.com"
my_str= URL.replace("http://", "") # 나의 str= 왼쪽 글자를 공백으로 바꾸겠다 [규칙1]
print(my_str)
my_str= my_str[:my_str.index(".")] # my_str의 문자열에서 [.]직전 까지의 위치를 탐색해달라. [규칙2]
print(my_str)
password = my_str[:3] + str(len(my_str)) + str(my_str.count("e")) + "!"
print("{}의 비밀번호는 {}입니다.".format(URL, password))