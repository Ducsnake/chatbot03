import random
n=int(input('Nhập các phần tử:'))
a=set(random.randint(-10,10)for i in range(n))
print('Set A:',a)
print('Min A:',min(a))
print('Max A:',max(a))
print('Tổng A:',sum(a))