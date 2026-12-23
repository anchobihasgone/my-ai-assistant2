import pandas as pd

df = pd.read_csv("students_missing.csv")

print("--- Первые 5 строк ---")
print(df.head())

print("\n--- Структура таблицы ---")
print("Размер (shape):", df.shape)
print("Столбцы (columns):", df.columns)
print("Типы данных (dtypes):\n", df.dtypes)
print("\nИнформация (info):")
df.info()

print("\n--- Количество пропусков ---")
print(df.isna().sum())

mean_score = df["Баллы"].mean().round(1)
df["Баллы"] = df["Баллы"].fillna(mean_score)
df["Посещено"] = df["Посещено"].fillna(0)

df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)

filtered_df = df[(df["Баллы"] >= 70) & (df["Посещено"] >= 15)]

filtered_df = filtered_df[filtered_df["Процент посещаемости"] >= 80]

sorted_df = filtered_df.sort_values(by="Баллы", ascending=False)

print("\n--- Статистика по баллам (исходная очищенная таблица) ---")
print("Средний балл:", df["Баллы"].mean().round(2))
print("Минимальный балл:", df["Баллы"].min())
print("Максимальный балл:", df["Баллы"].max())

final_df = sorted_df.reset_index(drop=True)

print("\n--- Итоговая таблица ---")
print(final_df)

final_df.to_csv("final_result_day9.csv", index=False, encoding="utf-8")
