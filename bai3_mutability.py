# Nhap vao du lieu

vnm = [68000, 68500, 0, 69000, 70000]

vnm[2] = 68200              # Sua loi bang cach mutability
vnm[-2:] = [69500, 71000]   # Cap nhat so lieu cuoi bang slicing Assignment.
muc_tieu = 70000
phien_cuoi = vnm[-1]        # Gia tri phien cuoi

# In ra kqua

print("=" * 52)

print(f"\nGia trị sau khi sửa lỗi: {vnm}")
if phien_cuoi >= muc_tieu:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")

print("=" * 52)