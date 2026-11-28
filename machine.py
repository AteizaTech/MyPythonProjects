print("Welcome to the ATM Machine")
print("____________________________________")

card_pin = int(input("Input your card pin: "))
balance = 20000

if card_pin == 1998:
    amount = int(input("Valid card pin. Enter amount to withdraw: "))

    if amount > balance:
        print("Insufficient funds")
    else:
        balance -= amount
        print(f"You withdrew {amount}")
        print(f"Your balance is {balance}")
else:
    print("Invalid card pin")