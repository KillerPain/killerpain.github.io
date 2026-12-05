payments = [100000, 250000, 50000]
print(payments)
print(payments[2])
print(len(payments))

payments.append(75000)
print(payments)

total = 0
for pay in payments:
    total = total + pay
print("Итого:", total)

big = []

for pay in payments:
    if pay > 80000:
        big.append(pay)

print(big, len(big))