def nhap_du_lieu_chi_tieu():
    """
    Hàm xử lý việc nhập tên món hàng và giá tiền từ bàn phím.
    Kết quả trả về là một danh sách các dictionary.
    """
    danh_sach = []
    print("--- CHƯƠNG TRÌNH NHẬP CHI TIÊU (Nhập 'done' để kết thúc) ---")
    
    while True:
        ten_mon = input("Nhập tên món hàng: ").strip()
        if ten_mon.lower() == 'done':
            break
        
        try:
            gia_tien = float(input(f"Nhập giá tiền cho '{ten_mon}': "))
            # Lưu vào danh sách dưới dạng dictionary để dễ quản lý
            danh_sach.append({
                "ten": ten_mon,
                "gia": gia_tien
            })
        except ValueError:
            print("Lỗi: Giá tiền phải là một con số. Vui lòng nhập lại món này.")
            
    return danh_sach

def xu_ly_va_xuat_file(danh_sach, ten_file="danh_sach_chi_tieu.txt"):
    """
    Hàm tính tổng tiền, tìm món đắt nhất và xuất kết quả ra file .txt.
    """
    if not danh_sach:
        print("Danh sách trống, không có dữ liệu để xử lý.")
        return

    # 1. Tính tổng số tiền
    tong_tien = sum(item['gia'] for item in danh_sach)

    # 2. Tìm món hàng có giá trị cao nhất
    mon_dat_nhat = max(danh_sach, key=lambda x: x['gia'])

    # 3. Xuất kết quả ra file .txt
    try:
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write("--- BÁO CÁO CHI TIÊU ---\n")
            f.write(f"{'STT':<5} {'Tên món hàng':<25} {'Giá tiền':<15}\n")
            f.write("-" * 45 + "\n")
            
            for i, item in enumerate(danh_sach, 1):
                f.write(f"{i:<5} {item['ten']:<25} {item['gia']:,.0f} VNĐ\n")
            
            f.write("-" * 45 + "\n")
            f.write(f"Tổng cộng: {tong_tien:,.0f} VNĐ\n")
            f.write(f"Món hàng đắt nhất: {mon_dat_nhat['ten']} ({mon_dat_nhat['gia']:,.0f} VNĐ)\n")
            
        print(f"\n[Thành công] Đã tính toán và xuất file: {ten_file}")
        print(f"Tổng tiền: {tong_tien:,.0f} VNĐ")
        print(f"Món đắt nhất: {mon_dat_nhat['ten']}")
        
    except IOError:
        print("Đã xảy ra lỗi khi ghi file.")

# Chạy chương trình chính
if __name__ == "__main__":
    # Bước 1: Gọi hàm nhập liệu
    data = nhap_du_lieu_chi_tieu()
    
    # Bước 2: Nếu có dữ liệu thì tiến hành xử lý và xuất file
    if data:
        xu_ly_va_xuat_file(data)
