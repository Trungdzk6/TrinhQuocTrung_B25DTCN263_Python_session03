def hiển_thị_menu():
    print("\n================== MENU ===================")
    print("  1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("  2. In ra giá trị các phần tử đang quản lý")
    print("  3. In ra giá trị các phần tử chẵn và tính tổng")
    print("  4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("  5. In ra các phần tử là số nguyên tố và tính tổng")
    print("  6. Nhập vào một số và thống kê trong mảng")
    print("  7. Thêm một phần tử vào vị trí chỉ định")
    print("  8. Thoát")
    print("============================================")


def nhập_mảng():
    mảng = []
    try:
        n = int(input("Nhập số phần tử: "))
        if n <= 0:
            print("⚠ Số phần tử phải lớn hơn 0!")
            return mảng
        for i in range(n):
            phần_tử = float(input(f"  Nhập phần tử thứ {i + 1}: "))
            mảng.append(phần_tử)
        print("✔ Nhập mảng thành công!")
    except ValueError:
        print("✘ Lỗi: Vui lòng nhập số hợp lệ!")
    return mảng


def in_mảng(mảng):
    if not mảng:
        print("Mảng đang trống!")
        return
    print("Các phần tử trong mảng:")
    for i, x in enumerate(mảng):
        giá_trị = int(x) if x == int(x) else x
        print(f"  [{i}] = {giá_trị}")
    print(f"Tổng số phần tử: {len(mảng)}")


def phần_tử_chẵn(mảng):
    if not mảng:
        print("Mảng đang trống!")
        return
    chẵn = [x for x in mảng if x % 2 == 0]
    if not chẵn:
        print("Không có phần tử chẵn nào trong mảng!")
    else:
        print("Các phần tử chẵn:", end=" ")
        for x in chẵn:
            print(int(x) if x == int(x) else x, end=" ")
        print()
        print(f"Tổng các phần tử chẵn: {int(sum(chẵn)) if sum(chẵn) == int(sum(chẵn)) else sum(chẵn)}")


def lớn_nhất_nhỏ_nhất(mảng):
    if not mảng:
        print("Mảng đang trống!")
        return
    lớn = mảng[0]
    nhỏ = mảng[0]
    vị_trí_lớn = 0
    vị_trí_nhỏ = 0
    for i in range(1, len(mảng)):
        if mảng[i] > lớn:
            lớn = mảng[i]
            vị_trí_lớn = i
        if mảng[i] < nhỏ:
            nhỏ = mảng[i]
            vị_trí_nhỏ = i
    lớn_in = int(lớn) if lớn == int(lớn) else lớn
    nhỏ_in = int(nhỏ) if nhỏ == int(nhỏ) else nhỏ
    print(f"Giá trị lớn nhất: {lớn_in}  (vị trí [{vị_trí_lớn}])")
    print(f"Giá trị nhỏ nhất: {nhỏ_in}  (vị trí [{vị_trí_nhỏ}])")


def là_nguyên_tố(n):
    n = int(n)
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def phần_tử_nguyên_tố(mảng):
    if not mảng:
        print("Mảng đang trống!")
        return
    nguyên_tố = [x for x in mảng if x == int(x) and là_nguyên_tố(x)]
    if not nguyên_tố:
        print("Không có phần tử nào là số nguyên tố!")
    else:
        print("Các số nguyên tố:", end=" ")
        for x in nguyên_tố:
            print(int(x), end=" ")
        print()
        print(f"Tổng các số nguyên tố: {int(sum(nguyên_tố))}")


def thống_kê(mảng):
    if not mảng:
        print("Mảng đang trống!")
        return
    try:
        số = float(input("Nhập số cần thống kê: "))
        đếm = mảng.count(số)
        số_in = int(số) if số == int(số) else số
        if đếm == 0:
            print(f"Số {số_in} không xuất hiện trong mảng.")
        else:
            print(f"Số {số_in} xuất hiện {đếm} lần trong mảng.")
    except ValueError:
        print("✘ Lỗi: Vui lòng nhập số hợp lệ!")


def thêm_phần_tử(mảng):
    try:
        giá_trị = float(input("Nhập giá trị phần tử cần thêm: "))
        vị_trí = int(input(f"Nhập vị trí cần chèn (0 đến {len(mảng)}): "))
        if 0 <= vị_trí <= len(mảng):
            mảng.insert(vị_trí, giá_trị)
            giá_trị_in = int(giá_trị) if giá_trị == int(giá_trị) else giá_trị
            print(f"✔ Đã thêm {giá_trị_in} vào vị trí [{vị_trí}]!")
        else:
            print(f"✘ Vị trí không hợp lệ! (0 đến {len(mảng)})")
    except ValueError:
        print("✘ Lỗi: Vui lòng nhập số hợp lệ!")


def main():
    mảng = []
    print("Chào mừng đến với chương trình quản lý mảng!")

    while True:
        hiển_thị_menu()
        lựa_chọn = input("  Lựa chọn của bạn: ").strip()

        if lựa_chọn == "1":
            mảng = nhập_mảng()
        elif lựa_chọn == "2":
            in_mảng(mảng)
        elif lựa_chọn == "3":
            phần_tử_chẵn(mảng)
        elif lựa_chọn == "4":
            lớn_nhất_nhỏ_nhất(mảng)
        elif lựa_chọn == "5":
            phần_tử_nguyên_tố(mảng)
        elif lựa_chọn == "6":
            thống_kê(mảng)
        elif lựa_chọn == "7":
            thêm_phần_tử(mảng)
        elif lựa_chọn == "8":
            print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt! 👋")
            break
        else:
            print("✘ Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 8.")


if __name__ == "__main__":
    main()
