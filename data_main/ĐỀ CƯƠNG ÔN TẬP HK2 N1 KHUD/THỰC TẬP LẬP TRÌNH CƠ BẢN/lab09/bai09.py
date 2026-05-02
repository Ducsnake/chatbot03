def dao_nguoc_so(n, k=0):
    if n == 0:
        return k
    else:
        return dao_nguoc_so(n // 10, k * 10 + n % 10)
n = int(input("Nhập số cần đảo ngược: "))
print("Số đảo ngược của", n, "là", dao_nguoc_so(n))