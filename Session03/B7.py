n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    mảng = []
    for i in range(n):
        phần_tử = int(input(f"  Nhập phần tử thứ {i + 1}: "))
        mảng.append(phần_tử)

    là_fibonacci = True

    # Kiểm tra phần tử đầu tiên phải là 0
    if mảng[0] != 0:
        là_fibonacci = False

    # Kiểm tra phần tử thứ hai phải là 1
    if n >= 2 and mảng[1] != 1:
        là_fibonacci = False

    # Kiểm tra công thức: a[i] = a[i-1] + a[i-2]
    if là_fibonacci:
        for i in range(2, n):
            if mảng[i] != mảng[i - 1] + mảng[i - 2]:
                là_fibonacci = False
                break

    if là_fibonacci:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")
