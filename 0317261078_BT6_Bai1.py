def calculate_emi(principal, annual_rate, months):
    r = annual_rate / 12                      # Lãi suất tháng
    if r == 0:                                # Tránh chia cho 0 khi lãi = 0%
        emi = principal / months
    else:
        factor = (1 + r) ** months
        emi = principal * r * factor / (factor - 1)
    total_interest = emi * months - principal
    return emi, total_interest                # Trả về tuple (emi, total_interest)


# In kết quả
emi, interest = calculate_emi(1_000_000_000, 0.12, 12)
print(f"Trả mỗi tháng: {emi:,.0f} VNĐ | Tổng lãi phải trả: {interest:,.0f} VNĐ")