def bad_character(P):
    table = {}

    for i in range(len(P)):
        table[P[i]] = i

    return table


def BoyerMoore(T, P):
    table = bad_character(P)
    n = len(T)
    m = len(P)
    s = 0

    while s <= n - m:
        j = m - 1

        while j >= 0 and P[j] == T[s + j]:
            j -= 1

        if j < 0:
            print("Pattern found at index", s)
            s += 1
        else:
            char = T[s + j]
            s += max(1, j - table.get(char, -1))


T = "ABABCABCABAB"
P = "ABCAB"

BoyerMoore(T, P)