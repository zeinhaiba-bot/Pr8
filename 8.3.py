num = int(input("Введите целое число "))
n=0

for i in range(1, num + 1):
    if i % 2 == 1:
        n += i
    else:
        n -= i

print(f"Итого>>{n}")