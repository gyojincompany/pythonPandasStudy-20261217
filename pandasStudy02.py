import pandas as pd
import numpy as np

dic01 = {
            'age':[20,15,12,45,50,12,31,32,48,52],
            'name':["홍길동","이순신","김유신","강감찬",
                "이몽룡","성춘향","임꺽정","이수양","김기수","강수영"],
            'height':[175,180,165,172,182,162,165,191,175,176]
    }

df1 = pd.DataFrame(dic01)
print(df1)

print(df1.head()) # 처음 5개 행만 출력->데이터 확인용
print(df1.tail()) # 마지막 5개 행만 출력

print(df1.shape) # (10,3) -> 행의 수와 열의 수->데이터 확인용
print(df1.columns) # 열의 이름 목록 반환

print(df1.info()) # 데이터 정보 확인

print(df1.describe()) # 기초 통계 정보

print(df1.describe(include='all'))

print(df1["name"]) # 이름 열만 가져오기

print(df1["height"]) # 키 열만 가져오기

print(df1["age"])  # 나이 열 가져오기

print(df1[["name","height"]]) # 원하는 특정 열만 가져오기->이름 , 키 열만 가져오기

print(df1.name) # 이름 열만 가져오기

print("----------------------------------")

# 행가져오기 -> iloc

print(df1.iloc[0]) # 첫 번째 행 가져오기->행 1개의 정보를 가지고 있는 객체 타입으로 반환

print(df1.iloc[1]) # 두 번째 행 가져오기

print(df1.iloc[0:2]) # 0~1 첫번째, 두번째 행 가져오기->데이터 프레임으로 반환
print(df1.iloc[2:6]) # 행 슬라이싱

print(df1.iloc[0,1]) # 첫번째 행의 2번째 열 가져오기(name)
print(df1.iloc[1,0:2]) # 두번째 행의 첫번째, 두번째 열만 가져오기
print(df1.iloc[:,2])

print("--------------------------------")
result1 = df1[df1["age"]>=20] # 나이가 20살 이상인 사람만 검색
print(result1)

result2 = df1[(df1["height"]>=170) & (df1["age"]<=20)]
print(result2)

print("--------------------------------")
# 나이의 오름차순 정렬
print(df1.sort_values(by="age"))

# 나이의 내림차순 정렬
print(df1.sort_values(by="age", ascending=False))

# 새로운 열 추가
df1["score"] = [80,70,100,60,50,90,65,45,75,100]
print(df1)

df1.score = df1.score + 5 # score열의 모든 값에 5 더하기 추가
print(df1)

# 새로운 행 추가
new_data = {
    "age":17,
    "name":"강수장",
    "height":178,
    "score":80,
}

df1.loc[1] = new_data # loc[n] -> n: 새로운 행으로 수정(기존 데이터 행 삭제)
print(df1)
df1.loc[len(df1)] = new_data # len(df1)->모든 행의 갯수-> 마지막 인덱스 + 1
print(df1)

# 행 삭제하기
df1 = df1.drop(1) # 인덱스 1 삭제->인덱스 자체가 결번
print(df1)

# 각종 통계 함수 사용하기
print("합계:",df1["score"].sum())
print("평균:",df1["score"].mean())
print("최고점수:",df1["score"].max())
print("최저점수:",df1["score"].min())
print("중앙값:",df1["score"].median())
print("표준편차:",df1["score"].std())
print("사분위수:",df1["score"].quantile(0.75)) # 사분위수 75%

print(df1)

# 데이터프레임->csv, xls로 저장하기
df1.to_csv("df1.csv", index=False, encoding="utf-8")

print("csv 파일 저장 완료!")

df1.to_excel("df1.xlsx", index=False)

print("엑셀 파일 저장 완료!")

df2 = pd.read_excel("df1.xlsx")
print(df2)