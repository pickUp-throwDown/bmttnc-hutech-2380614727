import re


def tinh_tong_duong_am(chuoi):
    # Tìm tất cả các số nguyên (bao gồm cả số âm có dấu '-' phía trước)
    danh_sach_so = re.findall(r'-?\d+', chuoi)
    tong_duong = 0
    tong_am = 0
    for so_str in danh_sach_so:
        so = int(so_str)
        if so > 0:
            tong_duong += so
        elif so < 0:
            tong_am += so
    return tong_duong, tong_am


chuoi_nhap = input("Nhập chuỗi cần tính: ")
duong, am = tinh_tong_duong_am(chuoi_nhap)
print(f"Giá trị dương: {duong}. Giá trị âm: {am}.")
