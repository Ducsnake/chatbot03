import sys
sys.path.append('C:/16A1_KHDL/PythonPracticeLabMK2/lab10/hinhhoc')
import hinhhoc
print('Nhập số đo 3 cạnh tam giác:')
a=int(input('a = '))
b=int(input('b = '))
c=int(input('c = '))
print(hinhhoc.is_TamGiac(a,b,c))
print('Chu vi tam giác :',hinhhoc.Chuvitamgiac(a,b,c))
print('Diện tích tam giác :',hinhhoc.S_TamGiac(a,b,c))
d=int(input('Nhập số đo cạnh hình vuông: d = '))
print('Chu vi hình vuông :',hinhhoc.ChuviHinhvuong(d))
print('Diện tích hình vuông :',hinhhoc.Dien_tich_hinh_vuong(d))