# import pandas as pd
# import matplotlib.pyplot as plt

# #1

# df = pd.read_csv('studentss.csv')

# #8

# result = df.groupby('Группа')['Баллы'].mean().reset_index()
# print(result)

# #10

# result.to_csv('avg_attendance.csv', index=False)

# print("Файл avg_attendance.csv успешно сохранен:")
# print(result)

# #15, 17, 20

# df = pd.read_csv('studentss.csv')

# avg_scores = df.groupby('Группа')['Баллы'].mean()

# plt.figure(figsize=(6, 4))
# avg_scores.plot(kind='bar', rot=0, color=['#4C72B0', '#55A868'], width=0.5)

# plt.title('Средний балл по группам')
# plt.xlabel('Группа')
# plt.ylabel('Средний балл')
# plt.ylim(0, 100)
# plt.grid(axis='y', linestyle='--', alpha=0.6)
# plt.tight_layout()
# plt.savefig('avg_group_scores.png')  
# plt.show()

# plt.figure(figsize=(8, 4))
# plt.plot(df['Имя'], df['Баллы'], marker='o', linestyle='-', color='#DD8452', linewidth=2)

# plt.title('Баллы студентов')
# plt.xlabel('Имя студента')
# plt.ylabel('Баллы')
# plt.ylim(50, 100)
# plt.grid(True, linestyle='--', alpha=0.6)
# plt.tight_layout()

# plt.savefig('students_scores.png')
# plt.show()

# #24

# #Для построения столбчатой диаграммы plt.bar(x, height) библиотека matplotlib сопоставляет каждый элемент из списка по оси X
# # с соответствующим значением высоты столбца по оси Y (пара «категория — значение»). В вашем коде для группы "C" не хватает числового значения
# # в списке scores.

# #Исправление

# groups = ["A", "B", "C"]
# scores = [10, 20, 30]

# plt.bar(groups, scores)
# plt.show()

# #25

# df = pd.read_csv('studentss.csv')

# group_summary = df.groupby('Группа')['Баллы'].agg(
#     Средний_балл='mean',
#     Минимум='min',
#     Максимум='max',
#     Количество_студентов='count'
# ).round(2).reset_index()

# group_summary.to_csv('group_summary.csv', index=False)
# print("Задание 25. Итоговая таблица:")
# print(group_summary)

# plt.figure(figsize=(6, 4))
# plt.bar(group_summary['Группа'], group_summary['Средний_балл'], color=['#4C72B0', '#55A868'], width=0.5)
# plt.title('Средний балл по учебным группам')
# plt.xlabel('Группа')
# plt.ylabel('Средний балл')
# plt.ylim(0, 100)
# plt.grid(axis='y', linestyle='--', alpha=0.6)
# plt.tight_layout()
# plt.savefig('task25_avg_scores.png')
# plt.show()


# #26
# sample_products = pd.DataFrame({
#     'Категория': ['Электроника', 'Электроника', 'Одежда', 'Одежда', 'Книги', 'Книги'],
#     'Товар': ['Ноутбук', 'Мышь', 'Куртка', 'Футболка', 'Python для всех', 'Алгоритмы'],
#     'Цена':[32000, 10999, 15899, 3256, 599, 2500],
#     'Количество': [5, 20, 10, 35, 15, 12]
# })
# sample_products.to_csv('products.csv', index=False)

# df_prod = pd.read_csv('products.csv')

# cat_analysis = df_prod.groupby('Категория').agg(
#     Средняя_цена=('Цена', 'mean'),
#     Общее_количество=('Количество', 'sum')
# ).round(2).reset_index()

# cat_analysis.to_csv('category_analysis.csv', index=False)
# print("\nЗадание 26. Итоговая таблица по товарам:")
# print(cat_analysis)

# plt.figure(figsize=(7, 4))
# plt.bar(cat_analysis['Категория'], cat_analysis['Средняя_цена'], color='#DD8452', width=0.5)
# plt.title('Средняя цена товаров по категориям')
# plt.xlabel('Категория')
# plt.ylabel('Средняя цена (руб.)')
# plt.grid(axis='y', linestyle='--', alpha=0.6)
# plt.tight_layout()
# plt.savefig('task26_avg_price.png')
# plt.show()


# #27

# data = {
#     'Группа': ['1ИИ-1', '1ИИ-1', '1ИИ-1', '1ИИ-1', '1ИИ-1', '1ИИ-2', '1ИИ-2', '1ИИ-2', '1ИИ-2', '1ИИ-2'],
#     'Имя': ['Анна', 'Иван', 'Сергей', 'Елена', 'Дмитрий', 'Олег', 'Мария', 'Ирина', 'Павел', 'Ольга'],
#     'Тест1':[67, 69, 14, 88, 32, 30, 42, 52, 77, 70],
#     'Тест2': [88, 74, 80, 95, 68, 94, 70, 91, 79, 85]
# }
# df_tests = pd.DataFrame(data)

# test_stats = df_tests.groupby('Группа')[['Тест1', 'Тест2']].agg(['mean', 'min', 'max']).round(2)

# test_stats.columns = [f'{col}_{stat}' for col, stat in test_stats.columns]
# test_stats = test_stats.reset_index()

# test_stats.to_csv('tests_summary.csv', index=False)
# print("\nЗадание 27. Статистика по тестам:")
# print(test_stats)

# mean_plot_data = df_tests.groupby('Группа')[['Тест1', 'Тест2']].mean()

# ax = mean_plot_data.plot(kind='bar', rot=0, figsize=(7, 4), color=['#4C72B0', '#C44E52'])
# plt.title('Сравнение средних результатов Теста 1 и Теста 2 по группам')
# plt.xlabel('Группа')
# plt.ylabel('Средний балл')
# plt.ylim(0, 100)
# plt.legend(['Тест 1 (среднее)', 'Тест 2 (среднее)'])
# plt.grid(axis='y', linestyle='--', alpha=0.6)
# plt.tight_layout()
# plt.savefig('task27_tests_comparison.png')
# plt.show()


# #Предскажи результат

# #1

# # Группа
# # A    80.0
# # B    80.0
# # Name: Баллы, dtype: float64

# #2

# # Группа
# # A    2
# # B    1
# # Name: Баллы, dtype: int64

# #3

# # (2, 2)