def failure(P):
    F = [0] * len(P)
    k = 0

    for j in range(1, len(P)):
        while k > 0 and P[j] != P[k]:
            k = F[k - 1]

        if P[j] == P[k]:
            k += 1

        F[j] = k

    return F


def KMP(T, P):
    F = failure(P)
    i = 0
    j = 0

    while i < len(T):
        if T[i] == P[j]:
            i += 1
            j += 1

        if j == len(P):
            print("Pattern found at index", i - j)
            j = F[j - 1]

        elif i < len(T) and T[i] != P[j]:
            if j > 0:
                j = F[j - 1]
            else:
                i += 1


T = "ABABCABCABAB"
P = "ABCAB"

KMP(T, P)