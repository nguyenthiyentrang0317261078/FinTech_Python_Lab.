# Nhap du lieu

tai_san = [150, 162, 158, 170, 175, 180]

# Tinh tong tai san
tong_tai_san = sum(tai_san)

# Tinh trung binh cong tai san
trung_binh_cong = tong_tai_san / len(tai_san)

# Tinh thang cao nhat
thang_cao_nhat = max(tai_san)
thang = tai_san.index(thang_cao_nhat) + 1

# Tinh tang truong
tang_truong = thang_cao_nhat - min(tai_san)

print("=" * 52)

# In ra ket qua
print(f"\nTong tai san: {tong_tai_san} VND")
print(f"Trung binh cong tai san: {trung_binh_cong:,.2f} VND")
print(f"Thang cao nhat: Thang {thang} voi gia tri: {thang_cao_nhat} VND")
print(f"Muc tang truong: {tang_truong} VND")

print("=" * 52)