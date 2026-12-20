# import numpy as np
# # Повторение одномерного массива
# # numbers = np.array([10, 20, 30, 40])
# # print(numbers)
# # print(numbers.shape)
# # print(numbers.ndim)


# # Первый двумерный массив
# data = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# print(data)
# print(data.ndim) # Массив двумерный
# print(data.shape) # 2 строки и 3 столбца
# print(data.size) # Всего 6 элементов


# # Два индекса
# print(data[0, 0])
# print(data[1, 2])


# # Получение целой строки
# print(data[0])


# # Получение целого столбца
# print(data[:, 1])


# # Изменение одного элемента
# data[0, 1] = 999
# print(data)


# # Изменение целой строки
# data[1] = [1, 2, 3]
# print(data)


# # Срез строк
# data = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(data[0:2])


# # Срез строк и столбцов одновременно
# print(data[0:2, 1:3])


# # Арифметика со всей таблицей
# data = np.array([[1, 2], [3, 4]])
# print(data + 10)
# print(data * 2)


# # Сумма, среднее, минимум и максимум
# data = np.array([[10, 20], [30, 40]])
# print(np.sum(data))
# print(np.mean(data))
# print(np.min(data))
# print(np.max(data))


# # Что такое axis
# # Параметр `axis` позволяет считать отдельно по строкам или столбцам.


# # axis=0 — по столбцам
# data = np.array([[10, 20, 30], [40, 50, 60]])
# print(np.sum(data, axis=0))


# # axis=1 — по строкам
# print(np.sum(data, axis=1))


# # Среднее по строкам и столбцам
# print(np.mean(data, axis=1))
# print(np.mean(data, axis=0))


# # np.arange() + reshape()
# numbers = np.arange(1, 13)
# print(numbers)
# table = numbers.reshape(3, 4)
# print(table)


# # Нули и единицы двумерной формы
# print(np.zeros((2, 3)))
# print(np.ones((3, 2)))


# # Сравнение двумерного массива с числом
# scores = np.array([[45, 67, 82], [91, 53, 74]])
# print(scores >= 60)


# # Фильтрация
# passed = scores[scores >= 60]
# print(passed)


# # Практический пример
# scores = np.array([
#     [70, 80, 90, 60],
#     [55, 75, 85, 95]
# ])

# print("Среднее по всем данным:", np.mean(scores))
# print("Среднее по группам:", np.mean(scores, axis=1))
# print("Среднее по заданиям:", np.mean(scores, axis=0))

