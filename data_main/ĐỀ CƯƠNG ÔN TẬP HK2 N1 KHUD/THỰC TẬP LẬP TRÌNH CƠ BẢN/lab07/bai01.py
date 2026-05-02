
chuoi_set=set()
while True:
    n=input('Nhập ký tự:')
    if n=="":
        break
    chuoi_set.add(n)
dd=['0','1','2','3','4','5','6','7','8','9']
kq=''
for i in str(chuoi_set):
    if i not in dd:
        kq+=i
print('Kí tự mới:',kq)