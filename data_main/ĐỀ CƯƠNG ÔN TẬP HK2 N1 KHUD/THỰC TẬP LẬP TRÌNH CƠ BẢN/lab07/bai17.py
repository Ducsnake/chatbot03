thi_sinh={1:(123456,'Nguyen Van A',7.8)}
n=int(input("mời nhập mã sinh viên: "))
for i in thi_sinh.values():
    if i[0]==n:
        print(i[1])
else:
    ho_va_ten=input('mời nhập tên: ')
    diem_thi=float(input('mời nhập điểm thi: '))
    thi_sinh[len(thi_sinh)+1]=(n,ho_va_ten,diem_thi)
print(thi_sinh)