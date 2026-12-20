import numpy as np

data = np.array([[70, 54, 67 ,69, 87],
                [14, 88, 32, 20, 42],  
                [62, 85, 30, 95, 50]
])

print("1. Исходная таблица:")
print(data)

print(f"\n2. Свойства массива:")
print(f"   Форма (shape): {data.shape}")
print(f"   Размерность (ndim): {data.ndim}")
print(f"   Общее количество элементов (size): {data.size}")

global_mean = data.mean()
print(f"\n3. Общее среднее значение: {global_mean:.2f}")

group_means = data.mean(axis=1)
print(f"4. Среднее каждой группы: {group_means}")

task_means = data.mean(axis=0)
print(f"5. Среднее каждого задания: {task_means}")

print(f"6. Минимальное значение: {data.min()}, Максимальное значение: {data.max()}")

above_60 = data[data >= 60]
print(f"7. Все значения 60 и выше: {above_60}")

below_mean = data[data < global_mean]
print(f"8. Все значения ниже общего среднего: {below_mean}")

first_row = data[0, :]
print(f"9. Первая строка: {first_row}")

last_col = data[:, -1]
print(f"10. Последний столбец: {last_col}")

fragment = data[0:2, 0:2]
print("11. Фрагмент 2x2:")
print(fragment)

print("\n12. Изменяем элемент с индексами [1, 2] с текущего значения на 100...")
data[1, 2] = 100
print("Таблица после изменения:")
print(data)

new_data = data + 5
print("\n13. Новый массив (после прибавления 5 к каждому элементу):")
print(new_data)

new_global_mean = new_data.mean()
print(f"\n14. Новое общее среднее значение: {new_global_mean:.2f}")
