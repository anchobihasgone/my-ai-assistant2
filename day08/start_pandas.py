import pandas as pd

# scores = pd.Series([70,80,90,65])
# print(scores)

# scores = pd.Series([70, 80, 90, 65])
# print(scores[0])
# print(scores[2])

# scores = pd.Series(
#     [70, 80, 90],
#     index=["Иванов", "Петров", "Сидорова"]
# )

# print(scores["Петров"])

# data = {
#     "Имя": ["Анна", "Иван", "Олег"],
#     "Баллы": [85, 72, 91]
# }

# df = pd.DataFrame(data)
# print(df)

#shape у DataFrame
# print(df.shape)

#columns — названия столбцов
# print(df.columns)

#index — индексы строк
# print(df.index)

#Выбор одного столбца
# print(df["Баллы"])

#Выбор нескольких столбцов
# print(df[["Имя", "Баллы"]])

#Добавим третий столбец
# df["Группа"] = ["1ИИ-1", "1ИИ-1", "1ИИ-2"]
# print(df)

#Столбец из одного значения
# df["Курс"] = 1
# print(df)

#Изменение столбца вычислением
# df["Баллы"] = df["Баллы"] + 5
# print(df)

#Создание нового вычисляемого столбца
# df["Баллы после бонуса"] = df["Баллы"] + 10
# print(df)

#Выбор строки через loc
# print(df.loc[0])

#Выбор строки через iloc
# print(df.iloc[1])

#Выбор конкретного значения через loc
# print(df.loc[0, "Имя"])

#Выбор нескольких строк через iloc
# print(df.iloc[0:2])

#Фильтрация строк по условию
# result = df[df["Баллы"] >= 80]
# print(result)

#Фильтрация по равенству
# result = df[df["Группа"] == "1ИИ-1"]
# print(result)

#Несколько условий
# result = df[(df["Баллы"] >= 70) & (df["Баллы"] <= 90)]
# print(result)

#Среднее значение
# print(df["Баллы"].mean())

#Минимум и максимум
# print(df["Баллы"].min())
# print(df["Баллы"].max())

#count() — количество непустых значений
# print(df["Баллы"].count())

#head() — первые строки
# print(df.head())
# print(df.head(2))

#tail() — последние строки
# print(df.tail(2))

#info() — краткая информация
# df.info()

#dtypes — типы столбцов
# print(df.dtypes)

#describe() — простая статистика
# print(df.describe())

#Практический пример: таблица студентов
# data = {
#     "Имя": ["Анна", "Иван", "Олег", "Мария"],
#     "Группа": ["1ИИ-1", "1ИИ-1", "1ИИ-2", "1ИИ-2"],
#     "Баллы": [85, 72, 91, 64]
# }

# df = pd.DataFrame(data)

# print("Исходная таблица:")
# print(df)

# print("Средний балл:", df["Баллы"].mean())
# print("80 и выше:")
# print(df[df["Баллы"] >= 80])
