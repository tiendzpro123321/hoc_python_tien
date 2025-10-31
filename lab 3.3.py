a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
if a > b:
    a, b = b, a
for i in range(a, b + 1):
    if i % 2 != 0:
        print(i)