# ==============================
# Trạm 1 (3.0 điểm): Tính tổng các số chẵn
# Yêu cầu: Viết chương trình tính tổng các số chẵn trong một danh sách các số nguyên


def tinh_tong_so_chan(danh_sach):
    tong = 0
    for so in danh_sach:
        if so % 2 == 0:
            tong += so
    return tong

# Thử nghiệm
danh_sach_so = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
tong_so_chan = tinh_tong_so_chan(danh_sach_so)
print("Tổng các số chẵn trong danh sách là:", tong_so_chan)


# ==============================
# Trạm 2 (4.0 điểm): Loại bỏ các phần tử trùng nhau
# Yêu cầu: Viết chương trình loại bỏ các phần tử trùng nhau trong danh sách.


def loai_bo_trung(danh_sach):
    ket_qua = []
    for phan_tu in danh_sach:
        if phan_tu not in ket_qua:
            ket_qua.append(phan_tu)
    return ket_qua

# Thử nghiệm
danh_sach_co_trung = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
danh_sach_khong_trung = loai_bo_trung(danh_sach_co_trung)
print("Danh sách sau khi loại bỏ phần tử trùng:", danh_sach_khong_trung)


# ==============================
# Trạm 3 (3.0 điểm): Kiểm tra chuỗi đối xứng
# Yêu cầu: Viết chương trình kiểm tra xem một chuỗi nhập vào có đối xứng hay không.


def kiem_tra_doi_xung(chuoi):
    return chuoi == chuoi[::-1]

# Thử nghiệm
chuoi_1 = "abcba"
chuoi_2 = "python"
print(f"Chuỗi '{chuoi_1}' đối xứng? {kiem_tra_doi_xung(chuoi_1)}")
print(f"Chuỗi '{chuoi_2}' đối xứng? {kiem_tra_doi_xung(chuoi_2)}")
