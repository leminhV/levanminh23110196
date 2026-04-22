def chuan_hoa(ho_ten):
    # Tách chuỗi thành danh sách các từ, tự động bỏ qua khoảng trắng thừa
    cac_tu = ho_ten.split()
    
    # Viết hoa chữ cái đầu của từng từ và chuyển các chữ còn lại về chữ thường
    cac_tu_chuan = [tu.capitalize() for tu in cac_tu]
    
    # Nối lại các từ bằng một khoảng trắng duy nhất
    return " ".join(cac_tu_chuan)

def giai_quyet_bai_toan(danh_sach_raw):
    # 1. Chuẩn hóa tất cả các tên trong danh sách
    danh_sach_sach = [chuan_hoa(ten) for ten in danh_sach_raw]
    
    # 2. Sắp xếp danh sách dựa trên Tên (từ cuối cùng của chuỗi)
    # x.split()[-1] giúp truy cập vào phần tử cuối cùng
    danh_sach_sach.sort(key=lambda x: x.split()[-1])
    
    return danh_sach_sach

# --- CHƯƠNG TRÌNH CHẠY THỬ ---
if __name__ == "__main__":
    # Danh sách đầu vào lộn xộn
    ds_khach_hang = [
        "  Le vAn miNH ", 
        "LE THe TrUNg", 
        " Nguyen TRUNG Son", 
        "Le CHi NgOc ",
        "  TrAn ThU Ha" 
    ]

    print("--- Danh sách gốc ---")
    print(ds_khach_hang)

    ket_qua = giai_quyet_bai_toan(ds_khach_hang)

    print("\n--- Danh sách sau khi chuẩn hóa và sắp xếp theo Tên ---")
    for i, ten in enumerate(ket_qua, 1):
        print(f"{i}. {ten}")