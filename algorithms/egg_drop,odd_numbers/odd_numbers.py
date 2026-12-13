# 1 odd number
def odd(arr):
    result = 0

    for x in arr:
        result ^= x

    return result

arr = [0, 0, 3, 4, 3, 6, 4]
print(odd(arr))

# 2 odd numbers
def two_odd(arr):
    total = 0

    for x in arr:
        total ^= x

    bit = total & (-total)

    first = 0
    second = 0

    for x in arr:
        if (x & bit) != 0:
            first = first ^ x
        else:
            second = second ^ x

    return first, second


arr = [2, 2, 3, 3, 4, 4, 5, 6]
print(two_odd(arr))