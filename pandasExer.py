import pandas as pd

data = {
    "이름":["홍길동","김철수","이영희","박민수","최민지"],
    "국어":[90,80,95,70,85],
    "영어":[85,90,90,65,95,],
    "수학":[95,75,85,80,90]
}

df = pd.DataFrame(data)

print(df)

df["총점"] = df["국어"] + df["영어"] + df["수학"]
print(df)
df["평균"] = df["총점"] / 3
print(df)

print(df["평균"].mean())

print(df.sort_values("평균",ascending=False))

df.to_csv("score.csv", index=False, encoding="utf-8")
print("csv 파일 저장 완료!")