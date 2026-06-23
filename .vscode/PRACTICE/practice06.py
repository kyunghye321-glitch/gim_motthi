# 리스트
# [] 순서를 가지는 객체의 집합
subway1 = 10
subway2 = 20
subway3 = 30

subway = [10, 20, 30]
print(subway) # [10, 20, 30]

subway = ['루이', '망고', '막내']
print(subway) #['루이', '망고', '막내']

#ex) 망고는 몇 번째 칸에 타고 있는가?
print(subway.index('망고')) #1

subway.append("네코") #append: 리스트 맨 뒤에 항목을 하나 더 추가
print(subway) # ['루이', '망고', '막내', '네코']

subway.insert(1, "뽀또") #insert: 위치한 곳에 수식을 넣는 함수
print(subway) # ['루이', '뽀또', '망고', '막내', '네코']

print(subway.pop()) #맨 뒤에 있는 객체를 꺼내는 함수
print(subway) # ['루이', '뽀또', '망고', '막내']
print(subway.pop()) # 막내
print(subway) 
print(subway.pop())
print(subway)

subway.append("루이")
print(subway.count("루이")) # 같은 객체가 몇 개 있는지 확인하는 함수

num_list = [5,2,4,3,1]
num_list.sort() # sort: 정렬
print(num_list) # [1, 2, 3, 4, 5]

num_list.reverse() # reverse: 순서를 뒤집어주는 함수
print(num_list) # [5, 4, 3, 2, 1]

num_list.clear() # clear: 리스트 안의 내용을 전부 삭제
print(num_list)

# 다양한 문자 사용 가능
mix_list = ["망고", 30, True]
print(mix_list)

num_list = [5,2,4,3,1]
mix_list = ["망고", 30, True]
num_list.extend(mix_list) #extend: 리스트를 확장시키는 함수
print(num_list)

# 사전 공부 [중복X, 리스트{}]
cabinet = {3:"망고", 100:"막내"}
print(cabinet[3])
print(cabinet[100])

print(cabinet.get(3))
# []로 오류 출력 시 에러 발생 후 프로그램 종료
# .get()으로 오류 출력 시 'NONE' 출력값 발생 
print(cabinet.get(5, "루이")) #[수식에 5를 루이라는 이름으로 출력해줘]

#캐비넷 안에 수식이 있는지
print(3 in cabinet)
print(7 in cabinet)

#캐비넷의 수식 변경
cabinet = {'A-100':"망고", 'B-3':"막내"}
print(cabinet['A-100'])
print(cabinet['B-3'])
print(cabinet)
cabinet['A-100'] = '네코'
cabinet['C-5'] = '루이'
print(cabinet)

# 캐비넷의 수식 제거
del cabinet['A-100']
print(cabinet)

#캐비넷의 key만 출력
print(cabinet.keys())

#캐비넷의 value(수식)만 출력
print(cabinet.values())

#캐비넷의 key, value 모두 출력
print(cabinet.items())

cabinet.clear()
print(cabinet)