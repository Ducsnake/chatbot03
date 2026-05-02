def tinh_Xn(n):
    if n == 0:
        return 1
    else:
        sum = 0
        for i in range(n):
            sum += (n-i)**2 * tinh_Xn(i)
        return sum / n
print(tinh_Xn(4))