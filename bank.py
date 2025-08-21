'''
customers = []
user_id = 1

def find_user_by_id(id):
    for user in customers:
        if user["id"] == id:
            return user
    return None

while True:
    print("""
    1. Onboard user
    2. Withdraw
    3. Add cash
    4. Transfer
    5. Change PIN
    6. Exit
    """)

    user_input = int(input("Select operation: "))

    if user_input == 1:
        user_name = input("Name: ")
        user_amount = float(input("Amount: "))
        user_pin = input("Pin (4 digits): ")

        if len(user_pin) ==4:
            new_customer = {
                "name": user_name,
                "amount": user_amount,
                "password": int(user_pin),
                "id": user_id
            }
            user_id += 1
            customers.append(new_customer)
            print(f"User onboarded successfully with ID {new_customer['id']}")
        else:
            print("Invalid PIN. Must be 4 digits.")

    elif user_input == 2:  # Withdraw
        uid = int(input("Enter your ID: "))
        pin = int(input("Enter PIN: "))
        user = find_user_by_id(uid)

        if user and user["password"] == pin:
            amount = float(input("Enter amount to withdraw: "))
            if user["amount"] >= amount:
                user["amount"] -= amount
                print("Withdrawal successful. New balance:", user["amount"])
            else:
                print("Insufficient funds.")
        else:
            print("User not found or wrong PIN.")

    elif user_input == 3:  # Add cash
        uid = int(input("Enter your ID: "))
        pin = int(input("Enter PIN: "))
        user = find_user_by_id(uid)

        if user and user["password"] == pin:
            amount = float(input("Enter amount to deposit: "))
            user["amount"] += amount
            print("Cash added successfully. New balance:", user["amount"])
        else:
            print("User not found or wrong PIN.")

    elif user_input == 4:  # Transfer
        from_id = int(input("Your ID: "))
        pin = int(input("Enter your PIN: "))
        to_id = int(input("Recipient ID: "))
        amount = float(input("Amount to transfer: "))

        sender = find_user_by_id(from_id)
        receiver = find_user_by_id(to_id)

        if sender and sender["password"] == pin and receiver:
            if sender["amount"] >= amount:
                sender["amount"] -= amount
                receiver["amount"] += amount
                print("Transfer successful.")
            else:
                print("Insufficient balance.")
        else:
            print("Transfer failed. Check IDs and PIN.")

    elif user_input == 5:  # Change PIN
        uid = int(input("Enter your ID: "))
        old_pin = int(input("Enter old PIN: "))
        user = find_user_by_id(uid)

        if user and user["password"] == old_pin:
            new_pin = input("Enter new 4-digit PIN: ")
            if len(new_pin) == 4:
                user["password"] = int(new_pin)
                print("PIN changed successfully.")
            else:
                print("Invalid PIN format.")
        else:
            print("User not found or wrong PIN.")

    elif user_input == 6:
        print("Exiting program.")
        break

    else:
        print("Invalid option. Please select between 1 and 6.")

'''






print("""
1. Onboard user
2. Withdraw
3. Add cash
4. Transfer
5. Change PIN
""")

customers = []
user_id = 1

user_input = int(input("Select operation: "))

if user_input == 1:
    # Onboard user
    user_name = input("Name: ")
    user_amount = float(input("Amount: "))
    user_pin = input("Pin (4 digits): ")

    if len(user_pin) == 4:
        new_customer = {
            "name": user_name,
            "amount": user_amount,
            "password": int(user_pin),
            "id": user_id
        }
        user_id += 1
        customers.append(new_customer)
        print(f"User onboarded successfully with ID {new_customer['id']}")
    else:
        print("Invalid PIN. Must be 4 digits.")

elif user_input == 2:
    # Withdraw
    uid = int(input("Enter your ID: "))
    pin = int(input("Enter PIN: "))

    for user in customers:
        if user["id"] == uid and user["password"] == pin:
            amount = float(input("Amount to withdraw: "))
            if user["amount"] >= amount:
                user["amount"] -= amount
                print("Withdrawal successful. New balance:", user["amount"])
            else:
                print("Insufficient funds.")
            break
    else:
        print("User not found or wrong PIN.")

elif user_input == 3:
    # Add cash
    uid = int(input("Enter your ID: "))
    pin = int(input("Enter PIN: "))

    for user in customers:
        if user["id"] == uid and user["password"] == pin:
            amount = float(input("Amount to deposit: "))
            user["amount"] += amount
            print("Cash added successfully. New balance:", user["amount"])
            break
    else:
        print("User not found or wrong PIN.")

elif user_input == 4:
    # Transfer
    from_id = int(input("Your ID: "))
    pin = int(input("Your PIN: "))
    to_id = int(input("Recipient ID: "))
    amount = float(input("Amount to transfer: "))

    sender = None
    receiver = None

    for user in customers:
        if user["id"] == from_id and user["password"] == pin:
            sender = user
        if user["id"] == to_id:
            receiver = user

    if sender and receiver:
        if sender["amount"] >= amount:
            sender["amount"] -= amount
            receiver["amount"] += amount
            print("Transfer successful.")
        else:
            print("Insufficient balance.")
    else:
        print("Transfer failed. Check IDs and PIN.")

elif user_input == 5:
    # Change PIN
    uid = int(input("Enter your ID: "))
    old_pin = int(input("Enter old PIN: "))

    for user in customers:
        if user["id"] == uid and user["password"] == old_pin:
            new_pin = input("Enter new 4-digit PIN: ")
            if len(new_pin) == 4 and new_pin.isdigit():
                user["password"] = int(new_pin)
                print("PIN changed successfully.")
            else:
                print("Invalid PIN format.")
            break
    else:
        print("User not found or wrong PIN.")

else:
    print("Invalid selection.")

