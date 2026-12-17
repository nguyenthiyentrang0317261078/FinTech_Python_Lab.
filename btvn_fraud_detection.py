# Dữ liệu các phiên đăng nhập ngân hàng: (Thời_gian_chuỗi, Trạng_thái_đăng_nhập, IP_Truy_cập)
logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

# Yêu cầu 1: Dùng List Comprehension trích xuất danh sách IP của các lần đăng nhập "Thất bại"
failed_ips = [log[2] for log in logs if log[1] == "Thất bại"]
print("Danh sách IP đăng nhập thất bại:", failed_ips)

# Yêu cầu 2: Kiểm tra tổng số lần đăng nhập "Thất bại" >= 3
if len(failed_ips) >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")