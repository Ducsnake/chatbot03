def tim_ucln(numbers):
    if len(numbers) == 1:
        return numbers[0]
    else:
        return ucln(numbers[0], tim_ucln(numbers)(numbers[1:]))

def ucln(a, b):
    if b == 0:
        return a
    else:
        return ucln(b, a % b)

n = int(input("Nhap so phan tu cua day: "))
numbers = []
for i in range(n):
    number = int(input("Nhap so thu {}: ".format(i+1)))
    numbers.append(number)
print("Uoc chung lon nhat cua day so la:",tim_ucln(numbers)(numbers))

        