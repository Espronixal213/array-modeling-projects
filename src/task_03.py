def calc_sum_and_mean(arr):
    total = 0
    for x in arr:
        total += x
    mean = total / len(arr) if len(arr) > 0 else 0
    return total, mean

total_sum, mean_val = calc_sum_and_mean(arr_50)
print(f"Сумма элементов: {total_sum}, Среднее арифметическое: {mean_val:.2f}")
