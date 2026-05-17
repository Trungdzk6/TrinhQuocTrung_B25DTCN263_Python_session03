n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    mảng = []
    for i in range(n):
        phần_tử = float(input(f"  Nhập phần tử thứ {i + 1}: "))
        mảng.append(phần_tử)

    if n == 1:
        print("Mảng chỉ có 1 phần tử, không có số lớn thứ hai")
    else:
        # Tìm số lớn nhất và lớn thứ hai bằng vòng lặp
        lớn_nhất = lớn_thứ_hai = float('-inf')

        for x in mảng:
            if x > lớn_nhất:
                lớn_thứ_hai = lớn_nhất
                lớn_nhất = x
            elif x > lớn_thứ_hai and x != lớn_nhất:
                lớn_thứ_hai = x

        if lớn_thứ_hai == float('-inf'):
            print("Không tìm được số lớn thứ hai (các phần tử bằng nhau)")
        else:
            # In dạng int nếu là số nguyên
            if lớn_thứ_hai == int(lớn_thứ_hai):
                print(int(lớn_thứ_hai))
            else:
                print(lớn_thứ_hai)
