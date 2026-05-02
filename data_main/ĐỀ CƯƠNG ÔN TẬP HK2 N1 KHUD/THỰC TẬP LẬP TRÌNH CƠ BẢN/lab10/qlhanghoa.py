def nhap_tt(a):
    while True:
        ma_hang=input('Mã hàng: ')
        ten=input('Tên hàng: ')
        dvt=input('Đơn vị tính: ')
        don_gia=int(input('Đơn giá: '))
        so_luong=int(input('Số lượng: '))
        thanh_tien=don_gia*so_luong
        print('Thành Tiền: ',thanh_tien)
        thue=thanh_tien*0.1
        print('Thuế: ',thue)
        a.append({'Mã hàng':ma_hang,'Tên hàng':ten,'Đơn vị tính':dvt,'Đơn giá':don_gia,'Số lượng':so_luong,'Thành tiền':thanh_tien,'Thuế VAT':thue})
        tt=int(input('Thêm thông tin mặt hàng ? 0: Không '))
        if tt==0:
            break
    return
def sap_xep(a):
    b=sorted(a,reverse=True,key=lambda x:float(x['Thuế VAT']))
    print('Danh sách mặt hàng trước khi sắp xếp:')
    print('{:^15}{:^15}{:^15}{:^15}{:^15}{:^20}{:^20}'.format('Mã hàng',
        'Tên hàng','Đơn vị tính','Đơn giá','Số lượng','Thành tiền','Thuế VAT'))
    for x in a:
        print('{:^15}{:^15}{:^15}{:^15}{:^15}{:^20}{:^20}'.format(x['Mã hàng'],
        x['Tên hàng'],x['Đơn vị tính'],x['Đơn giá'],x['Số lượng'],x['Thành tiền'],x['Thuế VAT']))
    print('Danh sách mặt hàng sau khi sắp xếp:')
    print('{:^15}{:^15}{:^15}{:^15}{:^15}{:^20}{:^20}'.format('Mã hàng',
        'Tên hàng','Đơn vị tính','Đơn giá','Số lượng','Thành tiền','Thuế VAT'))
    for x in b:
        print('{:^15}{:^15}{:^15}{:^15}{:^15}{:^20}{:^20}'.format(x['Mã hàng'],
        x['Tên hàng'],x['Đơn vị tính'],x['Đơn giá'],x['Số lượng'],x['Thành tiền'],x['Thuế VAT']))