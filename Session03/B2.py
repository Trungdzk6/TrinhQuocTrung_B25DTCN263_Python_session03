nhập = input("Nhập mảng (cách nhau bởi dấu cách): ").strip()

if not nhập:
    print("Không có số lớn nhất")
else:
    mảng = list(map(int, nhập.split()))
    số_lớn_nhất = mảng[0]
    vị_trí = 0

    for i in range(1, len(mảng)):
        if mảng[i] > số_lớn_nhất:
            số_lớn_nhất = mảng[i]
            vị_trí = i

    print(f"Số lớn nhất: {số_lớn_nhất}")
    print(f"Vị trí: {vị_trí}")
