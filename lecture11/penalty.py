debt = int(input("Сумма долга: "))
days = int(input("Дней просрочки: "))

if days > 0 and debt > 0:
    penalty = debt * 0.001 * days
    print("Пеня", penalty)
else: 
    print("Пени нет")