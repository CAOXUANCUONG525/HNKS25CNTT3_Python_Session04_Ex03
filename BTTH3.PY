print("=== HỆ THỐNG QUẢN LÝ HÓA ĐƠN THEO CA - RIKKEI STORE ===")


so_luong_hd = int(input("Nhập tổng số lượng hóa đơn đã xuất trong ca: "))

if so_luong_hd <= 0:
    print("Không có hóa đơn nào được xuất trong ca này!")
else:
    max_hd = 0
    min_hd = 0
    for i in range(1, so_luong_hd + 1):
        gia_tri_hd = int(input(f"Nhập giá trị của hóa đơn thứ {i} (VND): "))
        if i == 1:
            max_hd = gia_tri_hd
            min_hd = gia_tri_hd
        else:
            if gia_tri_hd > max_hd:
                max_hd = gia_tri_hd  
                
            if gia_tri_hd < min_hd:
                min_hd = gia_tri_hd  
    print("\n--- KẾT QUẢ THỐNG KÊ GIÁ TRỊ HÓA ĐƠN CUỐI CA ---")
    print(f"Giá trị hóa đơn lớn nhất (Max): {max_hd} VND")
    print(f"Giá trị hóa đơn nhỏ nhất (Min): {min_hd} VND")
    print("------------------------------------------------")
