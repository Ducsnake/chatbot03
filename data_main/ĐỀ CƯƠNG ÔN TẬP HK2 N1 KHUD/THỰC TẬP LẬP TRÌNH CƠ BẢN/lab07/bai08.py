A={6,8.4,'hai','ba'}
count_so_nguyen=0
count_so_thuc=0
count_chuoi=0
for i in A:
    if isinstance(i,int):
        count_so_nguyen+=1
    elif isinstance(i,float):
        count_so_thuc+=1
    elif isinstance(i,str) :
        count_chuoi+=1
print('Số nguyên:',count_so_nguyen)
print('Số thực:',count_so_thuc)
print('Số chuỗi:',count_chuoi)