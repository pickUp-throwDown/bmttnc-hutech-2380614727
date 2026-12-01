import itertools

# Khởi tạo danh sách cần liệt kê hoán vị
danh_sach = [1, 2, 3]
# Sử dụng itertools.permutations() để lấy tất cả các hoán vị
cac_hoan_vi = list(itertools.permutations(danh_sach))

print("Tất cả các hoán vị của danh sách [1, 2, 3] là:")
for hv in cac_hoan_vi:
    print(list(hv))
