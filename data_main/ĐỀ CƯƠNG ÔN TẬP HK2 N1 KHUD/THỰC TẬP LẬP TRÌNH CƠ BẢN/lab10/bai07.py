import random
import dayso
day_so = dayso.sinh_day_so()
print("Dãy số:", day_so)
so_nt_chia_7 = dayso.tim_so_nt_va_chia_7(day_so)
print("Các số nguyên tố chia hết cho 7:", so_nt_chia_7)
tong_le = dayso.tinh_tong_so_le(day_so)
print("Tổng các số lẻ trong dãy:", tong_le)
so_chinh_phuong = dayso.tim_so_chinh_phuong(day_so)
if len(so_chinh_phuong) > 0:
    print("Các số chính phương trong dãy:", so_chinh_phuong)
else:
    print("Không có số chính phương trong dãy.")