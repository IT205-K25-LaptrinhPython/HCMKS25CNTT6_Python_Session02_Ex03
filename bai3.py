# Phân tích Input/Output
# Input (Đầu vào): * patient_name (Chuỗi - String): Họ và tên bệnh nhân do lễ tân nhập.
# patient_age (Số nguyên - Integer): Tuổi của bệnh nhân.
# Output (Đầu ra):
# Nếu dữ liệu hợp lệ: Hệ thống in ra Phiếu khám bệnh điện tử gồm Tên, Tuổi và Kết quả phân luồng.
# Nếu dữ liệu không hợp lệ (Edge Cases): Hệ thống không in phiếu khám, thay vào đó in ra Thông báo lỗi và kết thúc.

# Đề xuất giải pháp:
# Sử dụng phương thức .strip() khi nhận patient_name để loại bỏ các khoảng trắng ở đầu và cuối. 
# Nếu sau khi strip() mà chuỗi rỗng thì xác định là lỗi bẫy 1.
# Sử dụng khối lệnh try...except kết hợp chuyển đổi kiểu dữ liệu int() để bắt lỗi nếu người 
# dùng nhập chữ vào trường tuổi. Đồng thời dùng toán tử logic (< 0 hoặc > 150) để bắt bẫy 2.
# Sử dụng cấu trúc if-elif-else tuần tự để xử lý logic phân luồng y tế như yêu cầu.

# Pseudocode:
# BẮT ĐẦU
#     Nhập patient_name
#     Nhập patient_age_input
#     NẾU patient_name rỗng:
#         In "LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!"
#         KẾT THÚC CHƯƠNG TRÌNH        
#     THỬ CHUYỂN patient_age_input thành số nguyên patient_age:
#         NẾU patient_age < 0 HOẶC patient_age > 150:
#             In "LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!"
#             KẾT THÚC CHƯƠNG TRÌNH
#     NẾU LỖI CHUYỂN ĐỔI:
#         In "LỖI: Tuổi không hợp lệ!"
#         KẾT THÚC CHƯƠNG TRÌNH        
#     NẾU patient_age < 6:
#         triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
#     NẾU LÀ patient_age >= 80:
#         triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
#     TRÁI LẠI:
#         triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."       
#     IN PHIẾU KHÁM BỆNH (Gồm patient_name, patient_age, triage_result)
# KẾT THÚC


patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi của bệnh nhân: "))
if patient_name.strip() == '':
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
    print(f"Họ và tên bệnh nhân: {patient_name}")
    print(f"Tuổi: {patient_age}")
    print(f"Kết quả phân luồng: {triage_result}")