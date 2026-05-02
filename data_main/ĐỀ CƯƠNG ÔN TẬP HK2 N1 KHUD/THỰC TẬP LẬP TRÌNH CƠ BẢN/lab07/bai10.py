m=int(input('Nhập m:'))
n=int(input('Nhập n:'))
sum=0
dd_m={}
dd_n={}
def kiem_tra(number, digits):
    while number > 0:
        a = number % 10
        if a in digits:
            digits[a] += 1
        else:
            digits[a] = 1
        number //= 10
kiem_tra(m, dd_m)
kiem_tra(n, dd_n)
for a, count in dd_m.items():
    if a in dd_n:
        sum += a
    else:
        continue
print("Tổng các chữ số chung của m và n là: ", sum)