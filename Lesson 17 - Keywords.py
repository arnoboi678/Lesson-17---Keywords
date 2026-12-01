def calculate_change(paid, price):
    change = paid - price
    return change

chips = 5
water = 2
soda = 7
lollies = 4
bundle = 15
print('SNACK VENDING MACHINE!')
snack_choice = input("The avaliable snacks are 'chips', 'water', 'soda', 'lollies' and a 'bundle' of all. ").lower().strip()
if snack_choice == 'chips':
    price = 5
    print("Chips cost $",chips)
elif snack_choice == 'water':
    price = 2
    print("Water costs $",water)
elif snack_choice == 'soda':
    price = 7
    print("Soda costs $",soda)
elif snack_choice == 'lollies':
    price = 4
    print("Lollies cost $",lollies)
elif snack_choice == 'bundle':
    price = 15
    print("The bundle of all costs $",bundle)
else:
    print("INVALID OPTION!\nPerhaps you spelt incorrectly.")
total_price = 0
cash_inserted = 0
while True:
    cash = int(input('Insert either $1, $2, $5 and $10 (Write without $ sign)'))
    if cash != 1 and cash != 5 and cash != 2 and cash != 10:
        print('INVALID CASH!\nTry again.')
        continue
    cash_inserted += cash
    print(f"Cash inserted - {cash_inserted}.")
    if cash_inserted >= price:
        print("Enough cash inserted.")
        break
change_due = calculate_change(cash_inserted, price)
# PART 9: Print a short summary of the purchase

print("\nPURCHASE SUMMARY")

print("Snack Price:",price)

print("Coins Inserted:",cash_inserted)

print("Change Given:", change_due)


print("Thanks for your purchase!")

# End of program