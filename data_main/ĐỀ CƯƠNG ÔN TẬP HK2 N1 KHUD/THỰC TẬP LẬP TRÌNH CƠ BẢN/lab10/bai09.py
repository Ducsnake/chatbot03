import qlyhanghoa
ds_hang_hoa = qlyhanghoa.nhap_hang_hoa()
for hang_hoa in ds_hang_hoa:
    hang_hoa.thanh_tien()
qlyhanghoa.sap_xep_hang_hoa_giam_theo_thue(ds_hang_hoa)