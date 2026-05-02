n=int(input("mời nhập số nhân viên "))
nhan_vien=dict()
for i in range(n):
    ma_nv=int(input(f"mời nhập mã nhân viên thứ {i+1}: "))
    while ma_nv>9999 and ma_nv<1000:
        ma_nv=int(input(f'mời nhập lại mã nhân viên thứ {i+1}: '))
    ho_ten=input(f"mời nhập họ tên nhân viên thứ{i+1}: ")
    while len(ho_ten)>20:
        ho_ten=input(f"mời nhập lại họ tên nhân viên thứ {i+1}: ")
    nam_sinh=int(input(f"mời nhập năm sinh của nhân viên thứ {i+1}: "))
    luong=int(input(f"mời nhập lương của người thứ {i+1}: "))    
    nhan_vien[i+1]=(ma_nv,ho_ten,nam_sinh,luong)
x=int(input("mời nhập mã nhân viên cần tìm: "))
for j in nhan_vien.values():
    if j[0]==x:
        for k in j:
            print(k)
        break
else:
    print("mã nhân viên không tồn tại")
y=int(input('mời nhập mã nhân viên cần tăng lương: '))
for l in nhan_vien.values():
    if l[0]==y:
        l=list(l)
        l[3]+=1000000
        l=tuple(l)
        print(f"lương của nhân viên {l[1]} sau khi tăng 1000000 là: {l}")
        break
else:
    print("mã nhân viên không tồn tại")
z=int(input("mời nhập mã nhân viên cần xóa: "))
del_list=list(nhan_vien.values())
for m in del_list:
    if z==m[0]:
        z=del_list.index(m)
        del nhan_vien[z+1]
        print(f"danh sách sau khi xóa {nhan_vien}")
        break
else:
    print('mã nhân viên không hợp lệ')
giam_dan=sorted(del_list,key=lambda item: item[2] ,reverse=True)
for i in range(len(giam_dan)):
    nhan_vien[i+1]=giam_dan[i]
print(f"sắp xếp {nhan_vien}")