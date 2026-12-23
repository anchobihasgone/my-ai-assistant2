# import pandas as pd

# #Загрузка CSV через read_csv()

# df = pd.read_csv("students.csv")
# print(df)

# print(df.head())

# print(df.head(3))

# print(df.tail(2))

# print(df.shape)

# print(df.columns)

# print(df.dtypes)

# df.info()

# print(df["Баллы"])

# print(df[["Имя", "Баллы"]])

# result = df[df["Баллы"] >= 80]
# print(result)

# result = df[df["Группа"] == "1ИИ-1"]
# print(result)

# result = df[(df["Баллы"] >= 70) & (df["Посещено"] >= 16)]
# print(result)

# result = df[(df["Баллы"] >= 90) | (df["Посещено"] == 20)]
# print(result)

# sorted_df = df.sort_values("Баллы")
# print(sorted_df)

# sorted_df = df.sort_values("Баллы", ascending=False)
# print(sorted_df)

# sorted_df = df.sort_values(["Группа", "Баллы"], ascending=[True, False])
# print(sorted_df)

# df["Пропущено"] = 20 - df["Посещено"]
# print(df)

# df["Процент посещаемости"] = df["Посещено"] / 20 * 100
# print(df)

# df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)
# print(df)

# df = df.rename(columns={"Баллы": "Тестовый балл"})
# print(df)

# #Загрузка таблицы с пропусками

# missing_df = pd.read_csv("students_missing.csv")
# print(missing_df)

# print(missing_df.isna())

# print(missing_df.isna().sum())

# print(missing_df[missing_df["Баллы"].notna()])

# missing_df["Баллы"] = missing_df["Баллы"].fillna(0)
# print(missing_df)

# average = missing_df["Баллы"].mean()
# missing_df["Баллы"] = missing_df["Баллы"].fillna(average)

# clean_df = missing_df.dropna()
# print(clean_df)

# clean_df = clean_df.reset_index(drop=True)
# print(clean_df)

# df.to_csv("result.csv", index=False, encoding="utf-8")

# result = df[df["Баллы"] >= 80]
# result.to_csv("high_scores.csv", index=False, encoding="utf-8")




# #Практический пример целиком

# df = pd.read_csv("students.csv")

# df["Пропущено"] = 20 - df["Посещено"]
# df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)

# result = df[(df["Баллы"] >= 70) & (df["Посещено"] >= 16)]
# result = result.sort_values("Баллы", ascending=False)

# print(result)
# result.to_csv("result.csv", index=False, encoding="utf-8")