import random

arr_50 = [random.randint(-100, 100) for _ in range(50)]
print("Первые 10 элементов:", arr_50[:10])
print("Последние 10 элементов:", arr_50[-10:])
