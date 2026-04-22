import matplotlib.pyplot as plt

# 1. Dữ liệu gốc
sales_data = {'Laptop': 10, 'Mouse': 50, 'Keyboard': 30}
price_list = {'Laptop': 15000000, 'Mouse': 200000, 'Keyboard': 500000}

def xu_ly_du_lieu(sales, prices):
    """Tính toán mọi thứ 1 lần duy nhất và trả về danh sách chi tiết."""
    bao_cao_chi_tiet = []
    tong_cong = 0
    
    for item, qty in sales.items():
        revenue = qty * prices[item]
        tong_cong += revenue
        bao_cao_chi_tiet.append({'ten': item, 'sl': qty, 'tien': revenue})
        
    return bao_cao_chi_tiet, tong_cong

def hien_thi_va_luu(data, total, filename="bao_cao.txt"):
    header = f"{'Mặt hàng':<15} | {'Số lượng':<10} | {'Doanh thu (VND)':<15}"
    line = "-" * 45
    footer = f"TỔNG DOANH THU: {total:>26,.0f} VND"

    # In ra console và Ghi vào file cùng lúc
    content = [header, line]
    for sp in data:
        content.append(f"{sp['ten']:<15} | {sp['sl']:<10} | {sp['tien']:>15,.0f}")
    content.extend([line, footer])

    # Hiển thị
    report_text = "\n".join(content)
    print(report_text)

    # Lưu file
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report_text)

def ve_bieu_do(data):
    names = [x['ten'] for x in data]
    values = [x['sl'] for x in data]
    
    plt.bar(names, values, color=['skyblue', 'salmon', 'lightgreen'])
    plt.title('SỐ LƯỢNG ĐÃ BÁN')
    plt.show()

# --- xử lý data ---
data_list, total_val = xu_ly_du_lieu(sales_data, price_list)
hien_thi_va_luu(data_list, total_val)
ve_bieu_do(data_list)