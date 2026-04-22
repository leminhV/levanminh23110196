def chuyen_doi_nhiet_do():
    print("\n--- CHUYỂN ĐỔI NHIỆT ĐỘ ---")
    print("1. Từ độ C sang độ F")
    print("2. Từ độ F sang độ C")
    
    try:
        lua_chon = int(input("Chọn (1 hoặc 2): "))
        gia_tri = float(input("Nhập giá trị nhiệt độ: "))
        
        if lua_chon == 1:
            # Công thức: F = C * 1.8 + 32
            ket_qua = gia_tri * 1.8 + 32
            print(f"==> {gia_tri}°C bằng {ket_qua:.2f}°F")
        elif lua_chon == 2:
            # Công thức: C = (F - 32) / 1.8
            ket_qua = (gia_tri - 32) / 1.8
            print(f"==> {gia_tri}°F bằng {ket_qua:.2f}°C")
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError:
        print("Lỗi: Vui lòng chỉ nhập số, không nhập ký tự chữ!")

def chuyen_doi_tien_te():
    print("\n--- CHUYỂN ĐỔI TIỀN TỆ (USD <-> VND) ---")
    try:
        ty_gia = float(input("Nhập tỷ giá hiện tại (1 USD = ? VND): "))
        print("1. Chuyển từ USD sang VND")
        print("2. Chuyển từ VND sang USD")
        lua_chon = int(input("Chọn (1 hoặc 2): "))
        
        so_tien = float(input("Nhập số tiền muốn chuyển đổi: "))
        
        if lua_chon == 1:
            ket_qua = so_tien * ty_gia
            print(f"==> {so_tien:,.2f} USD = {ket_qua:,.0f} VND")
        elif lua_chon == 2:
            ket_qua = so_tien / ty_gia
            print(f"==> {so_tien:,.0f} VND = {ket_qua:,.2f} USD")
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError:
        print("Lỗi: Dữ liệu nhập vào phải là số!")
    except ZeroDivisionError:
        print("Lỗi: Tỷ giá phải lớn hơn 0!")

def main():
    while True:
        print("\n" + "="*30)
        print("CÔNG CỤ CHUYỂN ĐỔI ĐA NĂNG")
        print("1. Chuyển đổi nhiệt độ")
        print("2. Chuyển đổi tiền tệ")
        print("3. Thoát")
        
        try:
            chon_chinh = int(input("Lựa chọn của bạn: "))
            
            if chon_chinh == 1:
                chuyen_doi_nhiet_do()
            elif chon_chinh == 2:
                chuyen_doi_tien_te()
            elif chon_chinh == 3:
                print("Tạm biệt!")
                break
            else:
                print("Vui lòng chọn từ 1 đến 3.")
        except ValueError:
            print("Lỗi: Lựa chọn menu phải là số nguyên!")

if __name__ == "__main__":
    main()