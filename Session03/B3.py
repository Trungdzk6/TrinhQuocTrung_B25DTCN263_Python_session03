n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    mảng = []
    for i in range(n):
        phần_tử = float(input(f"  Nhập phần tử thứ {i + 1}: "))
        mảng.append(phần_tử)

    # Đếm số nguyên âm (là số âm VÀ là số nguyên)
    đếm = 0
    for x in mảng:
        if x < 0 and x == int(x):
            đếm += 1

    print(đếm)
