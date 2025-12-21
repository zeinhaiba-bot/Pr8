m = int(input("Cтартовое количество организмов"))
p = int(input("Среднесуточное увеличесние в процентах"))
n = int(input("Количество дней для размножения"))

current = m
for day in range(1, n + 1):
    print(day, current)
    current = current + current * p / 100
