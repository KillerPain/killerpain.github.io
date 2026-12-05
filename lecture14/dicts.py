case = {"number": "2-101/2026", "client": "ТОО Альфа", "amount": 1500000}
print(case["client"])
print(case["amount"])

case["status"] = "выйграно"
print(case)

votes = ["Алия", "Бекзат", "Алия", "Дана", "Алия", "Бекзат"]
counts = {}
for name in votes:
    counts[name] = counts.get(name, 0) + 1
print(counts)