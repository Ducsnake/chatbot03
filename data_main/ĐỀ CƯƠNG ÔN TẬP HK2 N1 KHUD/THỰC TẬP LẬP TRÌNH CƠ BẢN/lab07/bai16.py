students = {}
def Nhap_diem(diem):
  return int(round(diem))
while True:
  ma_sv = input("Nhập mã sinh viên: ")
  if not ma_sv.isdigit() or len(ma_sv) != 6:
    print("Mã sinh viên không hợp lệ. Vui lòng nhập lại.")
    continue
  ten_sv = input("Nhập tên sinh viên: ")
  diem_sv = input("Nhập điểm số: ")
  try:
    diem_sv = float(diem_sv)
    if not 0 <= diem_sv <= 10:
      raise ValueError
    diem_sv = Nhap_diem(diem_sv)
  except ValueError:
    print("Điểm số không hợp lệ. Vui lòng nhập lại.")
    continue
  students[ma_sv] = {
      "name": ten_sv,
      "diem": diem_sv
  }
  if input("Nhập thêm thông tin sinh viên? (Y/N): ") not in ["y", "Y"]:
    break
sorted_students = sorted(students.values(), key=lambda student: student["diem"], reverse=True)
print("Danh sách sinh viên theo thứ tự giảm dần điểm số:")
for student in sorted_students:
  print(f"{student['name']} - điểm số: {student['diem']}")