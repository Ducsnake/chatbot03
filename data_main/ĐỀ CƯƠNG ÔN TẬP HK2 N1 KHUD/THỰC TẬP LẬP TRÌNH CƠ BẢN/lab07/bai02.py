number=input('Nhập số tự nhiên:')
for i in number.split():
      number_list=[int(i)]
A=set(number_list)
print('Tạp hợp A chứa các phần tử của danh sách là:',A)