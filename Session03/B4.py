n = int(input("Nhập số phần tử n: "))

mảng = []
for i in range(n):
    ký_tự = input(f"  Nhập ký tự thứ {i + 1}: ")
    mảng.append(ký_tự)

# Lọc ra các ký tự số
ký_tự_số = [c for c in mảng if c.isdigit()]

if ký_tự_số:
    print(*ký_tự_số)
else:
    print("Không có ký tự số")
