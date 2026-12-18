from datetime import timezone, datetime, date, timedelta


texts = ["01/08/2024", "15/08/2024", "31/02/2024", ""]

valid = []
next_days = []
invalid = []

for text in texts:
    try:
        parsed = datetime.strptime(text, "%d/%m/%Y").date()
    except ValueError:
        invalid.append(text)
        continue
    valid.append(parsed)
    next_days.append(parsed + timedelta(days=1))

print(valid)
print(next_days)
print(invalid)
