def là_số(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    mảng = []
    for i in range(n):
        ký_tự = input(f"  Nhập phần tử thứ {i + 1}: ")
        mảng.append(ký_tự)

    # Lọc các phần tử là số và tính tổng
    các_số = [float(x) for x in mảng if là_số(x)]

    if not các_số:
        print("Không có phần tử nào là số")
    else:
        tổng = sum(các_số)
        # In dạng int nếu là số nguyên, float nếu có phần thập phân
        if tổng == int(tổng):
            print(int(tổng))
        else:
            print(tổng)
