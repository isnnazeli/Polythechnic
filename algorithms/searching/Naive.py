def naive(T, P):
    n = len(T)
    m = len(P)
    positions = []

    for i in range(n - m + 1):
        j = 0

        while j < m and T[i + j] == P[j]:
            j += 1

        if j == m:
            positions.append(i)

    return positions


T = "ABABCABCABAB"
P = "ABCAB"

print(naive(T, P))