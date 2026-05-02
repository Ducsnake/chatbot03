a = [1, 2, 3, 2, 4]
n = len(a)
k = []
b=a
d = {}
for i in range(n):
    for j in range(i+1, n):
        if a[i]+1 == a[j]:
            k.append((i, j))
print('Từ điển:',k)

for i in range(len(b)):
    if b[i] + 1 in d:
        d[b[i] + 1].append(i)
    else:
        d[b[i] + 1] = [i]
kq = []
for i in range(len(b)):
    if b[i] in d:
        for j in d[b[i]]:
            if i < j:
                kq.append((i, j))
print('Từ điển:',kq)