def manual_reverse(arr):
    res = arr.copy()
    left, right = 0, len(res) - 1
    while left < right:
        res[left], res[right] = res[right], res[left]
        left += 1
        right -= 1
    return res

reversed_50 = manual_reverse(arr_50)
print("Исходные первые 10:", arr_50[:10])
print("Развёрнутые последние 10 (стали первыми):", reversed_50[:10])
