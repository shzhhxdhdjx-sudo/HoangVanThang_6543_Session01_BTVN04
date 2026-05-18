# Phân tích Input / Output:

# Input:
# Hệ thống yêu cầu điều dưỡng nhập 3 thông tin: Mã bệnh nhân, Nhiệt độ cơ thể, Nhịp tim
# Kiểu dữ liệu ban đầu của dữ liệu nhập vào là str

# Output:
# Kiểu dữ liệu mong muốn của đầu ra:
# Mã bệnh nhân: str giữ nguyên
# Nhiệt độ cơ thể: str chuyển sang float
# Nhịp tim: str chuyển sang int 

# Giải pháp:
# Giải pháp 1: Ép kiểu trực tiếp khi nhập dữ liệu
# Giải pháp 2: Nhập dữ liệu dạng chuỗi sang ép kiểu sau
# Bảng so sánh:
#             Giải pháp 1                  ||                   Giải pháp 2
# Ít biến hơn                              || Nhiều biến hơn
# Ngắn gọn, viết nhanh                     || Dài hơn vì tách bước nhập và chuyển kiểu
# Khả năng kiểm tra dữ liệu hạn chế        || Tốt hơn dễ thêm validate
# Khả năng mở rộng hệ thống trung bình     || Cao hơn
# Chốt lựa chọn: 1 vì code ngắn gọn tiết kiệm bộ nhớ

print("--- HỆ THỐNG CHUẨN HÓA DỮ LIỆU SINH HIỆU ---")
patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_id}")
print(f"\nNhiệt độ cơ thể: {temperature} °C")
print(f"\nNhịp tim: {heart_rate} nhịp/phút")
