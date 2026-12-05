import json

f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close()

by_status = {}
for case in cases:
    s = case["status"]
    by_status[s] = by_status.get(s, 0) + 1
print(by_status)

total = 0
for case in cases:
    total = total + case["amount"]
print("Всего дел:", len(cases))
print("Средний иск:", round(total / len(cases)))