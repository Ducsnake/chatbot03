chieu_cao= [161, 182, 161, 154, 176, 170, 167, 171, 170, 174, 150, 142, 148, 165, 170, 178, 156, 145, 149, 163, 162, 159, 165, 165, 170, 180, 155, 159, 155, 153, 152, 162, 180, 168, 169, 168, 167, 170]
#pa
so_sv = len(chieu_cao)
print("Nhóm có số sinh viên là::", so_sv)
#pb
chieucao_tb= sum(chieu_cao)/(so_sv)
print("Chiều cao trung bình của lốp:", chieucao_tb)
#pc
lk_chieu_cao = set(chieu_cao)
print("Chiều cao của lớp là:", lk_chieu_cao)
print("Chiều cao trung bình của nhóm:", sum(lk_chieu_cao) / len(lk_chieu_cao))