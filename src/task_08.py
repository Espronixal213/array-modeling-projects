def cyclic_shift_right(arr, k=3):
    if not arr:
        return []
    k = k % len(arr)
    return arr[-k:] + arr[:-k]

test_arr = [1, 2, 3, 4, 5]
print("Пример сдвига [1, 2, 3, 4, 5] на 3 вправо:", cyclic_shift_right(test_arr, 3))
shifted_50 = cyclic_shift_right(arr_50, 3)
print("Сдвинутый основной массив (первые 10):", shifted_50[:10])
