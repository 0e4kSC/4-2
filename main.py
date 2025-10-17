name = input("Name: ")
shifts = int(input("Shifts: "))
trans = int(input("Transactions: "))
value = float(input("Value: "))

score = (value / trans) / shifts

if score <= 30:
    bonus = 50.00
else:
    if score <= 69:
        bonus = 75.00
    else:
        if score <= 199:
            bonus = 100.00
        else:
            bonus = 200.00

print("Name: " + name)
print("Bonus: $" + str(bonus))