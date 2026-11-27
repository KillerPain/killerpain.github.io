def penalty(debt, days):
    if (days > 0 and debt > 0):
        a = debt * 0.001 * days
        return a
    else:
        return 0

pen1 = penalty(50000, 10)
pen2 = penalty(12000000, 30)

print("Договр 1:", pen1)
print("Договор 2:", pen2)
print("Договор 3: ", penalty(800000, 0))

total = pen1 + pen2
print("Всего:", total)