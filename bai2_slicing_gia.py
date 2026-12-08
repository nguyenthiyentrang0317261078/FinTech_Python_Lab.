# Nhap vao du lieu

vic = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

phien_dau = vic[0:4]    # Gia tri cua 4 phien dau 
phien_cuoi = vic[-4:]   # Gia tri cua 4 phien cuoi
phien_chan = vic[::2]   # Gia tri cua cac phien chan

tb_cuoi = sum(phien_cuoi) / len(phien_cuoi)     # Tinh trung binh 4 phien cuoi
tb = sum(vic) / len(vic)                        # Tinh trung binh tat ca cac phien

print("=" * 52)

print(f"\nGia tri cua 4 phien dau: {phien_dau}")
print(f"Gia tri cua 4 phien cuoi: {phien_cuoi}")
print(f"Gia tri cua cac phien chan: {phien_chan}")
if tb_cuoi > tb:
    print(f"Tb 4 phien cuoi lon hon tb cac phien la {tb_cuoi:.2f}")
elif tb_cuoi < tb:
    print(f"Tb 4 phien cuoi nho hon tb cac phien la {tb:.2f}")

print("=" * 52)