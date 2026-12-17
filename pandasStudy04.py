import pandas as pd

df1 = pd.read_csv("accid_2025.csv", encoding="utf-8")
print(df1)

print(df1.head()) # 처음 5개 행만 출력->데이터 확인용
print(df1.tail()) # 마지막 5개 행만 출력

print(df1.shape) # (10,3) -> 행의 수와 열의 수->데이터 확인용
print(df1.columns) # 열의 이름 목록 반환

print(df1.info()) # 데이터 정보 확인

print(df1.describe()) # 기초 통계 정보

print(df1.describe(include='all'))