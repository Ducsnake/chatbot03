import matranvuong
matran = matranvuong.nhap_ma_tran()
print("Ma trận vừa nhập là:")
matranvuong.in_ma_tran(matran)
print("ma trận chuyển vị:")
matranvuong.in_ma_tran(matranvuong.ma_tran_chuyen_vi(matran))
if matranvuong.kiem_tra_doi_xung(matran):
    print("Ma trận đối xứng")
else:
    print("Ma trận không đối xứng")