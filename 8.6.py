import random
num = random.randint(1, 10)

for i in range(3):
    g = int(input("Введите число"))
    if g == num:
        print("Угадали!")
        break
    else:
        if i < 2:
            print(f"Неверно, загаданное число {'больше' if g < num else 'меньше'}")
        else:
            print("Неверно")
            print("Загаданное число:", num)