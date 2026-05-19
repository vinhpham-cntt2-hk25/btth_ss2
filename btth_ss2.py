import datetime

# 1. Nhập thông tin bệnh nhân
ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi_kham = float(input("Nhập chi phí khám: "))

# Lấy năm hiện tại để kiểm tra và tính tuổi
nam_hien_tai = datetime.datetime.now().year

# 2. Kiểm tra dữ liệu hợp lệ
if not ten.strip():
    print("Lỗi: Tên bệnh nhân không được để trống!")
elif not (1900 <= nam_sinh <= nam_hien_tai):
    print("Lỗi: Năm sinh không hợp lệ!")
elif so_ngay_benh < 0:
    print("Lỗi: Số ngày bị bệnh không hợp lệ!")
elif not (30 <= nhiet_do <= 45):
    print("Lỗi: Nhiệt độ không hợp lệ!")
elif chi_phi_kham <= 0:
    print("Lỗi: Chi phí khám không hợp lệ!")
else:
    # 3. Tính toán thông tin
    tuoi = nam_hien_tai - nam_sinh
    phu_phi = chi_phi_kham * 0.1
    tong_chi_phi = chi_phi_kham + phu_phi

    # 4. Phân loại tình trạng sức khỏe (Cấu trúc if - elif - else)
    if nhiet_do > 38 and so_ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    # 5. Đánh giá mức độ ưu tiên (Nested If - Điều kiện lồng nhau)
    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            muc_uu_tien = "Cấp cứu"
        else:
            muc_uu_tien = "Ưu tiên cao"
    else:
        muc_uu_tien = "Bình thường"

    # 6. Đánh giá mức chi phí (Toán tử 3 ngôi - Ternary operator)
    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    # 7. In kết quả
    print("\n--- KẾT QUẢ ---")
    print(f"Tên: {ten}")
    print(f"Tuổi: {tuoi}")
    print(f"Nhiệt độ: {nhiet_do} °C")
    print(f"Số ngày bệnh: {so_ngay_benh}")
    print()
    print(f"Tình trạng: {tinh_trang}")
    print(f"Mức độ ưu tiên: {muc_uu_tien}")
    print()
    print(f"Tổng chi phí: {tong_chi_phi} VND")
    print(f"Mức chi phí: {muc_chi_phi}")