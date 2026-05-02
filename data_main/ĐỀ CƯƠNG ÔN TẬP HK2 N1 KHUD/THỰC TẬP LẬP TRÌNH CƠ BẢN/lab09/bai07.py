def tim_bo_nghiem(N, n, x, i):
    if N == 0 and n == 0:
        print(x)
        return
    if n == 0:
        return
    for j in range(1, N+1):
        x[i] = j
        tim_bo_nghiem(N-j, n-1, x, i+1)
N = int(input("Nhập giá trị của phương trình N: "))
n = int(input("Nhập số lượng biến trong phương trình: "))
x = [0] * n
tim_bo_nghiem(N, n, x, 0)