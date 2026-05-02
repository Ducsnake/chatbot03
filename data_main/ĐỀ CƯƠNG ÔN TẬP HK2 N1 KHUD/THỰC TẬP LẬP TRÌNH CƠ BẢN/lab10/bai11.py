import sys
sys.path.append('C:/16A1_KHDL/PythonPracticeLabMK2/lab10/doicoso')
import doicoso
n=int(input('Nhập số nguyên n = '))
print(f'Số {n} đổi sang hệ nhị phân là {doicoso.nhiphan(n)}')
print(f'Số {n} đổi sang hệ bát phân là {doicoso.batphan(n)}')
print(f'Số {n} đổi sang hệ thập lục phân là {doicoso.thaplucphan(n)}')
str=input('Nhập chuỗi kí tự :')
a=doicoso.loai(str)
print(f'Chuỗi sau khi loại bỏ các kí tự không thoả mãn: {a}')
print(doicoso.phanloai(a))
if doicoso.phanloai(a)=='Chuỗi trên biểu diễn hệ cơ số 2 ':
    print('Đổi sang hệ 10:',doicoso.hcs2_hcs10(a))
elif doicoso.phanloai(a)=='Chuỗi trên biểu diễn hệ cơ số 8 ':
    print('Đổi sang hệ 10:',doicoso.hcs8_hcs10(a))
elif doicoso.phanloai(a)=='Chuỗi trên biểu diễn hệ cơ số 16 ':
    print('Đổi sang hệ 10:',doicoso.hcs16_hcs10(a))