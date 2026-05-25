# PHÂN TÍCH LỖI
# Nguyên nhân:
# - Khi in dữ liệu đã dùng sai biến.
# - Python không báo lỗi vì các biến đều tồn tại hợp lệ.
# - Đây là lỗi logic chứ không phải lỗi cú pháp.

# print('Tên bệnh nhân:', symptom)
# phải dùng biến name_patient

# print('Tuổi:', name_patient)
# phải dùng biến age

# print('Triệu chứng:', age)
# phải dùng biến symptom

# Vì vậy chương trình vẫn chạy nhưng dữ liệu hiển thị sai.


# CHƯƠNG TRÌNH ĐÃ SỬA
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')

name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print('\n--- PHIẾU KHÁM BỆNH ---')

print('Tên bệnh nhân:', name_patient)

print('Tuổi:', age)

print('Triệu chứng:', symptom)