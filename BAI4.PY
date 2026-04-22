import random
import os

# Tên file để lưu kỷ lục điểm cao
HIGHSCORE_FILE = "bảng_kỷ_lục.txt"

def doc_ky_luc():
    """Đọc số lần đoán ít nhất từ file."""
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            try:
                return int(f.read())
            except ValueError:
                return None
    return None

def luu_ky_luc(so_lan_doan):
    """Lưu kỷ lục mới nếu nó tốt hơn kỷ lục cũ."""
    ky_luc_cu = doc_ky_luc()
    if ky_luc_cu is None or so_lan_doan < ky_luc_cu:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(so_lan_doan))
        return True
    return False

def tro_choi_doan_so():
    so_bi_mat = random.randint(1, 100)
    luot_toi_da = 7
    so_lan_doan = 0
    
    print("="*40)
    print("CHÀO MỪNG ĐẾN VỚI TRÒ CHƠI ĐOÁN SỐ!")
    print("Máy tính đã chọn một số từ 1 đến 100.")
    print(f"Bạn có tối đa {luot_toi_da} lượt để tìm ra nó.")
    
    ky_luc = doc_ky_luc()
    if ky_luc:
        print(f"Kỷ lục hiện tại: {ky_luc} lần đoán.")
    else:
        print("Chưa có kỷ lục nào được thiết lập.")
    print("="*40)

    while so_lan_doan < luot_toi_da:
        try:
            so_lan_doan += 1
            print(f"\nLượt {so_lan_doan}/{luot_toi_da}:")
            doan = int(input("Nhập số bạn đoán: "))

            if doan == so_bi_mat:
                print(f" CHÚC MỪNG! Bạn đã đoán đúng số {so_bi_mat} ở lượt thứ {so_lan_doan}!")
                
                # Xử lý kỷ lục
                if luu_ky_luc(so_lan_doan):
                    print(" KỶ LỤC MỚI ĐÃ ĐƯỢC THIẾT LẬP!")
                break
            
            # Phản hồi Gợi ý Lớn hơn/Nhỏ hơn
            if doan < so_bi_mat:
                print("--- Gợi ý: Số cần tìm LỚN HƠN số bạn vừa đoán.")
            else:
                print("--- Gợi ý: Số cần tìm NHỎ HƠN số bạn vừa đoán.")

            # Tính năng gợi ý thêm (Số chẵn/lẻ) vào lượt thứ 3 hoặc 5
            if so_lan_doan == 3:
                loai = "CHẴN" if so_bi_mat % 2 == 0 else "LẺ"
                print(f"--- BẬT MÍ THÊM: Số bí mật là một số {loai}.")

        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")
            so_lan_doan -= 1 # Không tính lượt đoán nếu nhập sai định dạng

    else:
        print(f"\nTiếc quá! Bạn đã hết lượt. Số bí mật là: {so_bi_mat}")

if __name__ == "__main__":
    tro_choi_doan_so()