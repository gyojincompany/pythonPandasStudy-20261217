import pandas as pd

df1 = pd.read_csv("sample.csv")
print(df1)

# 연봉의 평균
yearPay = df1["연봉_만원"].mean()
print(f"연봉 평균: {yearPay*10000:,.0f}원")

print(df1.groupby("부서")[["연봉_만원"]].mean()) # 부서별 연봉 평균