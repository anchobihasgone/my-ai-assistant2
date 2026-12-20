import numpy as np

scores = np.array([45, 72, 58, 90, 33, 61, 85, 79, 52, 94])

print("1. Исходный массив:", scores)
print("2. Количество результатов:", scores.size)
print("3. Тип элементов массива:", scores.dtype)
print("4. Средний балл:", np.mean(scores))
print("5. Минимальный балл:", np.min(scores))
print("6. Максимальный балл:", np.max(scores))
print("7. Сумма всех баллов:", np.sum(scores))
print("8. Массив баллов 60 и выше:", scores[scores >= 60])
print("9. Массив баллов ниже 60:", scores[scores < 60])
print("10. Первые три результата:", scores[:3])
print("11. Последние три результата:", scores[-3:])

print("\n--- Изменение данных ---")

scores[0] = 50
print("Массив после замены элемента с индексом 0:", scores)

new_scores = scores + 5
print("Новый массив (все баллы +5):", new_scores)

print("Новый средний балл:", np.mean(new_scores))
