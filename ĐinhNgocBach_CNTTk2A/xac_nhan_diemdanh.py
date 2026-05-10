import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def xu_ly_du_lieu():
 # 1. Lấy dữ liệu từ ô nhập bằng phương thức .get()
    mssv = o_nhap_ma_sv.get()
    ho_ten = o_nhap_ho_ten.get()  
root = tk.Tk()
root.title("Quản lý Sinh viên - UHL")
root.geometry("400x350")
root.columnconfigure(1, weight=1)

# --- PHẦN GIAO DIỆN (Giữ nguyên từ Lộ trình 3) ---
tk.Label(root, text="Mã sinh viên:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
o_nhap_ma_sv = tk.Entry(root)
o_nhap_ma_sv.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

tk.Label(root, text="Họ và tên:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
o_nhap_ho_ten = tk.Entry(root)
o_nhap_ho_ten.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

# --- PHẦN MỚI: NÚT BẤM VÀ KẾT QUẢ ---
def xu_ly_du_lieu():
    # 1. Lấy dữ liệu từ các ô nhập bằng .get()
    # (Lưu ý: Bạn cần chắc chắn tên biến ô nhập Mã SV ở trên là o_nhap_ma_sv)
    mssv = o_nhap_ma_sv.get()
    ho_ten = o_nhap_ho_ten.get()
    
    # 2. Tạo câu chào giống hình mẫu
    thong_bao = f"Chào sinh viên: {ho_ten} ({mssv})"
    
    # 3. Cập nhật nhãn kết quả bằng .config() và đổi sang màu xanh (blue)
    nhan_ket_qua.config(text=thong_bao, fg="blue")
    
    # In ra terminal để theo dõi như hình 1
    print(f"Dữ liệu nhận được: MSSV: {mssv} - Họ tên: {ho_ten}")
# Nút bấm có tham số 'command' kết nối tới hàm xử lý
nut_xac_nhan = tk.Button(root, text="Xác nhận điểm danh", command=xu_ly_du_lieu)
nut_xac_nhan.grid(row=2, column=0, columnspan=2, pady=10)

# Nhãn hiển thị kết quả ngay trên giao diện
nhan_ket_qua = tk.Label(root, text="Hệ thống sẵn sàng", font=("Arial", 10, "italic"))
nhan_ket_qua.grid(row=3, column=0, columnspan=2, pady=20)

root.mainloop()
