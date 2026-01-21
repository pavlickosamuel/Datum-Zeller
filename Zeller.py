import math
date = (input("Zadaj dátum: (DD.MM.YYYY): "))
date_parts = date.split(".")
days_of_week = ["Sobota", "Nedeľa", "Pondelok", "Utorok", "Streda", "Štvrtok", "Piatok"]

q = int(date_parts[0])
m = int(date_parts[1])
y = int(date_parts[2])


if m < 3:
    m += 12
    y -= 1
else:
    m = m

k = y % 100
J = y // 100

h = (q + (13 * math.floor(m + 1)) // 5 + k + math.floor(k / 4) + math.floor(J // 4) - (2 * J)) % 7


print(date_parts)
print(days_of_week[h])
