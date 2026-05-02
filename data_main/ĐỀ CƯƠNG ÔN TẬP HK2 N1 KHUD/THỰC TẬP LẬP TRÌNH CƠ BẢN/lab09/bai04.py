def permutations(n, seq=[]):
    if len(seq) == n:
        print(seq)
    else:
        for i in range(1, n+1):
            if i not in seq:
                permutations(n, seq + [i])

n = int(input("Nhap so phan tu cua day: "))
permutations(n)