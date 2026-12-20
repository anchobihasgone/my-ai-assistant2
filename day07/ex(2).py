import numpy as np

# # #6
# matrix = np.array([[10, 20, 30],
#                    [40, 50, 60]])

# print("Исходный массив:")
# print(matrix)

# matrix[1] = [99, 88, 77]

# print("\nМассив после замены второй строки:")
# print(matrix)


# # #9
# matrix = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])

# print("Исходный массив:")
# print(matrix)

# last_column = matrix[:, -1]

# print("\nПоследний столбец:")
# print(last_column)



# #12
# matrix = np.array([[1, 2, 3, 4],
#                 [5, 6, 7, 8],
#                 [9, 10, 11, 12],
#                 [13, 14, 15, 16]
# ])

# print("Исходный массив 4x4:")
# print(matrix)

# fragment = matrix[1:3, 1:3]

# print("\nВырезанный фрагмент 2x2:")
# print(fragment)



# #15
# matrix = np.array([[10, 20, 30],
#                 [40, 50, 60],
#                 [70, 80, 90]])

# print("Исходная таблица 3x3:")
# print(matrix)

# matrix_sum = matrix.sum()  
# matrix_mean = matrix.mean()
# matrix_min = matrix.min()  
# matrix_max = matrix.max()  

# print("\n--- Результаты вычислений ---")
# print(f"Сумма всех элементов: {matrix_sum}")
# print(f"Среднее значение:     {matrix_mean}")
# print(f"Минимум:              {matrix_min}")
# print(f"Максимум:             {matrix_max}")



# #19
# matrix = np.array([[10, 20, 30],
#                 [40, 50, 60],
#                 [70, 80, 90]])

# print("Исходный массив:")
# print(matrix)

# column_means = matrix.mean(axis=0)

# print("\nСреднее каждого столбца:")
# print(column_means)



# #22
# # Нельзя сделать матрицу формы (5 x 3) из 12 элементов, потому что общее количество элементов
# # в исходном массиве должно строго равняться произведению размерностей новой формы.


# #25
# data = np.array([10, 30, 50, 60, 75, 80, 90, 100])

# print("Исходный массив данных:")
# print(data)

# result = data[(data >= 50) & (data <= 80)]

# print("\nЗначения от 50 до 80 включительно:")
# print(result)



# #29
# results = np.array([[85, 90, 78, 92, 88],  
#                     [72, 85, 90, 68, 80]]) 

# print("Таблица результатов (2 группы на 5 заданий):")
# print(results)

# group_means = results.mean(axis=1)

# task_means = results.mean(axis=0)

# total_min = results.min()
# total_max = results.max()

# print("\n--- Результаты ---")
# print(f"Среднее по каждой группе (Гр1, Гр2): {group_means}")
# print(f"Среднее по каждому заданию (1-5):    {task_means}")
# print(f"Минимальный балл во всей таблице:    {total_min}")
# print(f"Максимальный балл во всей таблице:    {total_max}")



# #30

# sales = np.array([[120, 150, 90, 200],  
#                   [110, 160, 85, 190]]) 

# print("Таблица продаж (3 дня x 4 товара):")
# print(sales)

# total_sales = sales.sum()

# daily_sums = sales.sum(axis=1)

# product_sums = sales.sum(axis=0)

# overall_mean = sales.mean()

# print("\n--- Результаты ---")
# print(f"Общая сумма продаж:          {total_sales}")
# print(f"Суммы продаж по дням (1-3):   {daily_sums}")
# print(f"Суммы продаж по товарам (1-4): {product_sums}")
# print(f"Общее среднее значение:      {overall_mean:.2f}")



# #31
# temperatures = np.array([[15, 18, 22, 20, 16],  
#                          [16, 20, 24, 22, 18]])

# print("Таблица температур (3 дня x 5 замеров):")
# print(temperatures)

# day_means = temperatures.mean(axis=1)

# column_means = temperatures.mean(axis=0)

# global_mean = temperatures.mean()

# above_average = temperatures[temperatures > global_mean]

# print("\n--- Результаты ---")
# print(f"Средняя температура каждого дня:    {day_means}")
# print(f"Средняя температура каждого столбца: {column_means}")
# print(f"Общая средняя температура:          {global_mean:.2f}")
# print(f"Все значения выше общего среднего:   {above_average}")


# # Предскажи результат
# #1 3

# #2 [2 5]

# #3 [40 60]

# #4 [15. 35.]

# #5[   [1 2 3]
# #     [4 5 6]   ]