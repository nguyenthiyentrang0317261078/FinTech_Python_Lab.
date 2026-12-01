from datetime import datetime
import math
import random

# 1. Nhận đầu vào 
von_ban_dau = float(input("Nhập số vốn ban đầu (triệu): "))    
so_nam = int(input("Nhập số năm dự kiến nghỉ hưu: "))       

# 2. Tính ngày lập kế hoạch và ngày đáo hạn hưu trí
ngay_lap = datetime.now()
try:
  ngay_dao_han = ngay_lap.replace(year=ngay_lap.year + so_nam)
except ValueError:
  # Xử lý trường hợp ngày 29/02 rơi vào năm không nhuận
  ngay_dao_han = ngay_lap.replace(year=ngay_lap.year + so_nam, day=28)

# 3. Mô phỏng Monte Carlo với 10 kịch bản (lợi suất mỗi năm từ -2% đến +12%)
ket_qua_kich_ban = []
for _ in range(10):
  # Tạo danh sách tăng từng năm
  he_so_nam = [1 + random.uniform(-0.02, 0.12) for _ in range(so_nam)]
  # Dùng math.prod để nhân dồn các hệ số qua từng năm
  tai_san_cuoi = von_ban_dau * math.prod(he_so_nam)
  ket_qua_kich_ban.append(tai_san_cuoi)

tai_san_thap_nhat = min(ket_qua_kich_ban)
tai_san_cao_nhat = max(ket_qua_kich_ban)

# 4. In kết 
print("\n=== BIÊN LAI KẾ HOẠCH HƯU TRÍ ===")
print(f"Ngày lập kế hoạch : {ngay_lap.strftime('%d/%m/%Y %H:%M:%S')}")
print(f"Ngày đáo hạn hưu trí: {ngay_dao_han.strftime('%d/%m/%Y')}")
print(f"Tài sản thấp nhất  : {tai_san_thap_nhat:,.2f} triệu")
print(f"Tài sản cao nhất   : {tai_san_cao_nhat:,.2f} triệu")