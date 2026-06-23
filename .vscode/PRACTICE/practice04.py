#문자열 처리 함수 공부
python = "Python is Amazing"
print(python.lower()) #lower: 알파벳을 전부 소문자로 출력
print(python.upper()) #upper: 알파벳을 전부 대문자로 출력
print(python[0].isupper()) #첫 번째 글자가 대문자인가? True / False
print(len(python)) #python 수식 문장의 글자 총 갯수 = 17
print(python.replace("Python", "Java")) #특정 단어를 바꿔주는 역할

# . → 객체의 기능(메서드)이나 데이터(속성)에 접근
# () → 함수를 실행하거나 메서드를 호출할 때 사용

index = python.index("n")
#문자열에서 "n"이 처음 나타나는 위치(index)를 찾는 것
print(index)
index = python.index("n", index +1)
# index에서 +1한 위치에서 찾아라 [시작위치부터 오른쪽으로 검색해라]
print(index)
print(python.find('JAVA'))
# 에러 값으로 -1이 나옴 (내가 원하는 값이 변수에 포함되지 않을 경우)
#print(python.index('JAVA')) #ValueError: substring not found [프로그램 종료]
print(python.count('n')) #문장 안에 'n'이 몇 개가 있는지

#문자열 포맷
print("a" + "b")
print("a" , "b")

#빙법1)
print("나는 %d살입니다." % 30) # %d에 값(정수)을 반영하겠다. [항상 정수만 가능]
print("나는 %s을 좋아해요." % '파이썬') # %s 값(문자열='string')을 반영하겠다
print("Apple 은 %c로 시작해요." % "A") # %c에 값(character=한 글자)을 반영하겠다
print("나는 %s살입니다." % 20) # %s는 모든 값 반영 가능
print("나는 %s색과 %s색을 좋아해요." % ("파란", "빨간")) # 복수 반영 가능, 반영 시 앞에서부터 순서대로 반영
print("원주율은 %f입니다." % 3.14) # %f에 값(실수)을 반영하겠다.

#빙법2)
print("나는 {}살입니다.".format(20))
print("나는 {}색과 {}색을 좋아해요.".format("파란", "빨간")) # %={} 의 역할
print("나는 {0}색과 {1}색을 좋아해요.".format("파란", "빨간")) # format의 n번째 위치에 있는 단어가 {}의 n번째 위치로 이동
print("나는 {1}색과 {0}색을 좋아해요.".format("파란", "빨간"))
print("나는 {2}색과 {0}색, 마지막으로 {1}색을 좋아해요.".format("노랑", "파랑", "빨강"))
# {}: placeholder[여긴 나중에 값을 넣을게]
# .format(): 빈칸에 ~를 넣어라

#방법3)
print("나는 {age}살이며, {color}색을 좋아해요.".format(age = 30, color = "파랑"))
print("나는 {age}살이며, {color}색을 좋아해요.".format(color = "파랑", age = 30))

#방법4) [V3.6 이상~]
age = 30
color = '파랑'
print(f"나는 {age}살이며, {color}색을 좋아해요.")
# F: format string의 준말 [F-string]

# 탈출문자 공부
# \n: 줄바꿈 | \" \': 문장 내 따옴표로 사용
print("백문이 불여일견\n백견이 불여일타")
print('저는 "나도코딩"입니다.')
print('저는 \"나도코딩\"입니다.') # 큰따옴표가 문장부호로 만들어주는 역할

# \\: 문장 내 \(슬러쉬)로 반영
print("c:\\Users\\DreamCatcher\\Desktop\\PythonWorkspace" )
# \r: 커서가 있는 단어를 맨 앞으로 이동
print("Seoul people\rKorea")
# \b: 백스페이스 (한 글자 삭제)
print("Redd\bApple")
# \t": 탭(TAB)
print("Red\tApple")