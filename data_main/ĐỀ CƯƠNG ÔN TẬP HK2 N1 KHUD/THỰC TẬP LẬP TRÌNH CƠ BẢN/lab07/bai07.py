import random
a=int(input('Độ dài tập hợp A:'))
b=int(input('Độ dài tập hợp B:'))
A=set(random.sample(input('Nhập ký tự số hoặc chữ cho tập hợp A:'),a))
B=set(random.sample(input('Nhập ký tự số hoặc chữ cho tập hợp B:'),b))
k=A.intersection(B)
print('Các phần tử chung của 2 tập hợp là:',k)