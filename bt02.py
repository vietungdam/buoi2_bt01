# Lỗi: Biến total_budget không cộng dồn mà liên tục bị reset về 0.

# Nguyên nhân: Đặt dòng total_budget = 0 trong vòng lặp.

# Cách sửa: Chuyển dòng total_budget = 0 ra ngoài vòng lặp.

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# ĐÃ FIX: Đưa biến khởi tạo tổng tiền ra NGOÀI vòng lặp để giữ lại giá trị cộng dồn
total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    
    # Nhập mức lương của từng người
    salary = int(input("Nhập mức lương (VNĐ): "))
    
    # Thực hiện thao tác cộng dồn liên tục vào chiếc hộp tổng
    total_budget = total_budget + salary

# Sau khi nhập xong toàn bộ mới in tổng tiền ra màn hình
print("-> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")