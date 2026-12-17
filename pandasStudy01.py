import pandas as pd
import numpy as np

list01 = [10,20,30,40]
print(list01)
s1 = pd.Series(list01) # 판다스의 데이터 형식인 시리즈로 변환->열 구조
print(s1)
print(s1[0])
s2 = pd.Series(list01, index=[100,200,300,400])
print(s2)
print(s2[100])
# print(s2[0]) -> 오류 발생
print(list(s2.index))
print(np.array(s2.values))

x = pd.Series([3,8,5,9], index=['서울','대구','부산','광주'])
y = pd.Series([2,4,5,1], index=['대구','부산','서울','대전'])
print(x)
print(y)
print(x+y)

medal = [1,3,2,4,2,3]
x = pd.Series(medal)
print(x)

print(pd.unique(x)) # 원소 중에서 중복값을 제거한 후에 ndarray로 반환


stu = {'민준':23, '현우':43, '서연':12, '동현':45}
x = pd.Series(stu) # 딕셔너리는 키를 index로 해서 바로 시리즈로 변환 가능
print(x)

print(x['민준'])
print("------------------------------")

medal = [1,3,2,4,2,3]
x = pd.Series(medal)
print(x[1:4])

print("--------------------------------")

stu = {'민준':23, '현우':43, '서연':12, '동현':45}
x = pd.Series(stu) # 딕셔너리는 키를 index로 해서 바로 시리즈로 변환 가능

print(x[1:3])

