def UCLN(a,b):
    if b==0:
        return a
    return UCLN(b,a%b)
def Phan_so_toi_gian(tu_so,mau_so):
    ucln=UCLN(tu_so,mau_so)
    x=tu_so//ucln
    y=mau_so//ucln
    print(f'Phân số tối giản:{x}/{y}')
tu_so=int(input('Nhập tử số:'))
mau_so=int(input('Nhập mẫu số:'))
Phan_so_toi_gian(tu_so,mau_so)