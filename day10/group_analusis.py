# import pandas as pd

# df = pd.read_csv("students.csv")
# print(df.head())

# #Первый groupby()

# grouped = df.groupby("Группа")["Баллы"].mean()
# print(grouped)

# #Средний балл по группам

# print(df.groupby("Группа")["Баллы"].mean())

# #Сумма по группам

# print(df.groupby("Группа")["Баллы"].sum())

# #Минимум и максимум

# print(df.groupby("Группа")["Баллы"].min())
# print(df.groupby("Группа")["Баллы"].max())

# #Количество строк в группе

# print(df.groupby("Группа")["Имя"].count())

# #Несколько показателей через agg()

# stats = df.groupby("Группа")["Баллы"].agg(["mean", "min", "max", "count"])
# print(stats)

# #reset_index()

# stats = df.groupby("Группа")["Баллы"].mean().reset_index()
# print(stats)

# #Группировка нескольких числовых столбцов

# result = df.groupby("Группа")[["Баллы", "Посещено"]].mean()
# print(result)

# #Простая категория через условие

# df["Статус"] = ["зачёт", "зачёт", "зачёт", "зачёт", "зачёт", "зачёт"]

# #Сортировка результата группировки

# result = df.groupby("Группа")["Баллы"].mean().reset_index()
# result = result.sort_values("Баллы", ascending=False)
# print(result)

# #Сохранение группировки в CSV

# result.to_csv("group_result.csv", index=False, encoding="utf-8")






# #Переходим к Matplotlib
# #Подключение Matplotlib

# import matplotlib.pyplot as plt

# x = [1, 2, 3, 4]
# y = [10, 20, 15, 30]

# plt.plot(x, y)
# plt.show()

# #Столбчатая диаграмма

# groups = ["1ИИ-1", "1ИИ-2"]
# average_scores = [78.3, 81.0]

# plt.bar(groups, average_scores)
# plt.show()

# #Заголовок графика

# plt.title("Средний балл по группам")

# #Подписи осей

# plt.xlabel("Группа")
# plt.ylabel("Средний балл")

# #Сетка

# plt.grid()





# #Полный пример столбчатой диаграммы

# import matplotlib.pyplot as plt

# groups = ["1ИИ-1", "1ИИ-2"]
# average_scores = [78.3, 81.0]

# plt.bar(groups, average_scores)
# plt.title("Средний балл по группам")
# plt.xlabel("Группа")
# plt.ylabel("Средний балл")
# plt.grid()
# plt.show()


# #Pandas + Matplotlib

# result = df.groupby("Группа")["Баллы"].mean().reset_index()

# plt.bar(result["Группа"], result["Баллы"])
# plt.title("Средний балл по группам")
# plt.xlabel("Группа")
# plt.ylabel("Средний балл")
# plt.show()




# #Линейный график

# plt.plot(df["Имя"], df["Баллы"])
# plt.title("Баллы студентов")
# plt.xlabel("Студент")
# plt.ylabel("Баллы")
# plt.show()

# #Маркеры на линии

# plt.plot(df["Имя"], df["Баллы"], marker="o")

# #Поворот подписей

# plt.xticks(rotation=45)

# #tight_layout()

# plt.tight_layout()

# #Сохранение графика

# plt.savefig("chart.png")

# #Полный пример с сохранением

# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.read_csv("studentss.csv")
# result = df.groupby("Группа")["Баллы"].mean().reset_index()

# plt.bar(result["Группа"], result["Баллы"])
# plt.title("Средний балл по группам")
# plt.xlabel("Группа")
# plt.ylabel("Средний балл")
# plt.grid()
# plt.tight_layout()
# plt.savefig("chart.png")
# plt.show()