import numpy as np
#6
# numbers = np.array([70, 25, 40, 90, 82])
# numbers[2] = 80
# print(numbers)

#9
# numbers = np.array([5, 10, 15, 20, 25, 30])
# indices = np.where(numbers == 25)[0]
# print(indices)
# print(numbers[1:5])

#12
# num_1 = np.array([10, 20, 30])
# num_2 = np.array([5, 2, 10])
# print(num_1 + num_2)
# print(num_1 - num_2)
# print(num_1 * num_2)

#14
# temp = np.array([10, 20, -10, -20])
# print(np.mean(temp))
# print(np.min(temp))
# print(np.max(temp))

#17
# array = np.arange(2, 32, 2)

# print(array)


#19, 20
# scores = np.array([45, 60, 72, 88, 51, 95])
# print("Логический результат scores >= 60:")
# print(scores >= 60)

# passed_scores = scores[scores >= 60]
# print("Новый массив (только 60 и выше):")
# print(passed_scores)

#21
# mean_score = np.mean(scores)
# print(f"Средний балл: {mean_score:.2f}")

# below_mean = scores[scores < mean_score]

# print("Значения ниже среднего:")
# print(below_mean)


#25
# time_array = np.array([15, 42, 28, 60, 18, 35])

# mean_time = np.mean(time_array)
# min_time = np.min(time_array)
# max_time = np.max(time_array)
# above_mean = time_array[time_array > mean_time]

# print(f"Все значения: {time_array}")
# print(f"Среднее время: {mean_time:.2f} мин.")
# print(f"Минимальное время: {min_time} мин.")
# print(f"Максимальное время: {max_time} мин.")
# print(f"Значения, которые больше среднего: {above_mean}")


#26
# time_array = np.array([15, 42, 28, 60, 18, 35])

# mean_time = np.mean(time_array)
# min_time = np.min(time_array)
# max_time = np.max(time_array)
# above_mean = time_array[time_array > mean_time]

# print(f"Все значения: {time_array}")
# print(f"Среднее время: {mean_time:.2f} мин.")
# print(f"Минимальное время: {min_time} мин.")
# print(f"Максимальное время: {max_time} мин.")
# print(f"Значения, которые больше среднего: {above_mean}")


#27
# old_prices = np.array([1200, 450, 890, 3100, 150, 620])

# new_prices = old_prices * 1.07

# mean_new_price = np.mean(new_prices)

# print(f"Старые цены: {old_prices}")
# print(f"Новые цены (с учетом +7%): {np.round(new_prices, 2)}")
# print(f"Средняя новая цена: {mean_new_price:.2f}")



#Предскажи результат
# 1 [3 6 9]

# 2 [20 30]

# 3 12

# 4 10.0

# 5 [70 90]