#  sử dụng random để sunh ra 3 chữ số đầu tiên mà k sd thư viện bên ngoài
import random

# Nhập thông tin bẹnh nhân
name = input('Nhập tên bệnh nhân: ')
gender = input('Nhập giới tính của bệnh nhân: ')
year_of_biirth_raw = input('Nhập ngày sinh bệnh nhân: ')
phone = input('Nhâp số điện thoại bệnh nhân: ')
email = input('Nhập email: ')
symptom = input('Nhập triệu chứng ban đầu: ')
fee_raw = input('Nhập chi phí khám: ')


#  ép kiểu
year_of_birth = int(year_of_biirth_raw)
fee = float(fee_raw)

# tạo mã tự động
random_num = random.randint(100, 999)
patient_code = f"BN{year_of_birth}{random_num}"

# hiển thị
print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã BN         : {patient_code}")
print(f"Tên           : {name} (str)")
print(f"Giới tính     : {gender} (str)")
print(f"Năm sinh      : {year_of_birth} (int)")
print(f"Điện thoại    : {phone} (str)")
print(f"Email         : {email} (str)")
print(f"Triệu chứng   : {symptom} (str)")
print(f"Chi phí       : {fee} VND (float)")