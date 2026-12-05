import sqlite3

con = sqlite3.connect("../firm.db")
sql = "SELECT number, client, amount FROM cases WHERE status = 'в работе'"
rows = con.execute(sql)
count = 0
total = 0

for row in rows:
    print(row[0], row[1], row[2])
    count = count + 1
    total = total + row[2]

print("Дел в работе:", count)
print("На сумму:", total)

con.close()