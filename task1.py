def divide_and_conquer(arr, left=None, right=None):
    if left is None or right is None:
        if not isinstance(arr, list) or not arr:
            return None, None
        left, right = 0, len(arr) - 1

    if left == right:
        return arr[left], arr[left]
    
    if right == left + 1:
        if arr[left] < arr[right]:
            return arr[left], arr[right]
        else:
            return arr[right], arr[left]
    
    mid = (left + right) // 2
    min_left, max_left = divide_and_conquer(arr, left, mid)
    min_right, max_right = divide_and_conquer(arr, mid + 1, right)

    return min(min_left, min_right), max(max_left, max_right)


arr = [7, 4, 6, 3, 9, 1, -1, -11]
minimum, maximum = divide_and_conquer(arr)
print(f"Мінімум: {minimum}, Максимум: {maximum}")
