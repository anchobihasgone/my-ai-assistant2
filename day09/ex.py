import pandas as pd
#10

# df = pd.read_csv("students.csv")
# print(df)

# result = df[(df["Баллы"] >= 75) & (df["Посещено"] >= 16)]
# print(result)

#14

# df = pd.read_csv("students.csv")

# sorted_df = df.sort_values(by=["Группа", "Баллы"], ascending=[True, False])
# print(sorted_df)

#18

# missing_df = pd.read_csv("students_missing.csv")
# print(missing_df.isna())

#21

# filled_df = missing_df.copy()
# mean_score = filled_df["Баллы"].mean()
# filled_df["Баллы"] = filled_df["Баллы"].fillna(mean_score)
# print(filled_df)

#22

# clean_df = missing_df.dropna().reset_index(drop=True)
# print(clean_df)

#25

# df = pd.read_csv("students.csv")
# high_scores = df[df["Баллы"] >= 80]
# high_scores.to_csv("high_scores.csv", index=False, encoding="utf-8")

#30

# df = pd.read_csv("products.csv")

# df["Стоимость"] = df["Цена"] * df["Количество"]

# df_sorted = df.sort_values(by="Стоимость", ascending=False)
# print("Отсортированная таблица:")
# print(df_sorted)

# min_price = 3000
# expensive_products = df_sorted[df_sorted["Цена"] > min_price]
# print(f"\nТовары с ценой выше {min_price}:")
# print(expensive_products)

# expensive_products.to_csv("expensive_products.csv", index=False, encoding="utf-8")


#31

# df = pd.read_csv("results.csv")

# print("Структура таблицы:")
# df.info()

# df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)

# filtered_df = df[df["Баллы"] >= 70]

# final_df = filtered_df.sort_values(by="Баллы", ascending=False)
# print("\nИтоговая таблица:")
# print(final_df)

# final_df.to_csv("filtered_results.csv", index=False, encoding="utf-8")


#Письменные прогнозы

#1

#    A
# 1  1
# 2  2
# 0  3

#2

#     A
# 1  20
# 2  30

#3

#    A  B
# 0  1  2
# 1  2  4
# 2  3  6

#4

# 0    False
# 1     True
# 2    False
# Name: A, dtype: bool

#5

# 2.0