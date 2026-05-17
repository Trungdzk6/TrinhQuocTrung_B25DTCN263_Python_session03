mảng = list(map(int, input("Nhập mảng (cách nhau bởi dấu cách): ").split()))

kết_quả = [x for x in mảng if x > 10]

if kết_quả:
    print(*kết_quả)
else:
    print("Không có số nào lớn hơn 10")
