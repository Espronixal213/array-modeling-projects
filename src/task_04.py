max_val, max_idx = arr_50[0], 0
min_val, min_idx = arr_50[0], 0

for i in range(1, len(arr_50)):
    if arr_50[i] > max_val:
        max_val, max_idx = arr_50[i], i
    if arr_50[i] < min_val:
        min_val, min_idx = arr_50[i], i

print(f"Максимум: {max_val} (индекс {max_idx})")
print(f"Минимум: {min_val} (индекс {min_idx})")
