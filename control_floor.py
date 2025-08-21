'''
password = input("Enter your password")
if password =="Tom":
	print("valid password")
else:
	print("incorrect")

'''


"""
18-25 Regular
26-35 VIP
36-40 VVIP
"""
'''
age=int(input("enter age:\n>>"))
if age >=18 and age <= 25:
	print("Regular")
elif age >=26 and age <=35:
	print("VIP")
elif age >=36 and age <= 40:
	print("VVIP")
else:
	print("sorry, You are not welcome Dude !!!")
'''


"""
Task1
if amount is more 50,000 20% discount
if amount is between  30,000  and 50,000 10% discount
if the amount is between 10,000 and 30,000 5% discount
write a program to calculate and print the doscont amount and final payment

amount = float(input("Enter Your amount\n>>"))
discount = 0

if amount > 50000:
    discount = 0.20 * amount
elif amount >= 30000:
    discount = 0.10 * amount
elif amount >= 10000:
    discount = 0.05 * amount
else:
    discount = 0

final_payment = amount - discount

print(f"Discount amount:{discount}")
print(f"Final payment:{final_payment}")

"""


'''
Task2
write a program that allow the user to
onborad user
withdraw
add cash
transfer
change pin
'''

print("""
1. onboar user
2. Withdraw
3. add cash
4. Tranfer
5. change Pin
""")
customers = []
user_id = 1
user_input = int(input("select operation:"))
if user_input >=1 and user_input <=6:
	if user_input ==1:
		user_name = input("Name:")
		user_amount = float(input("Amount:"))
		user_pin = input("pin:")
		if len(user_pin) ==4:
			new_customer = {
				"name": user_name,
				"amount": user_amount,
				"password":int(user_pin),
				"id": user_id
			}
			user_id +=1
			customers.append(new_customer)
		else:
			print("invalid pin lengthi")
for customer in customers:
	if customers["id"]==2:
		print(customer)
else:
	print("customer doest not Exist")


'''
user_score = int(input("Enter Your score:\n>>"))
if user_score >= 250 and user_score <=400:
	print("Eligible for Medicene")
elif user_score >=200 and user_score <=249:
	print("Eligoble for Engineering or science")
elif user_score >= 180 and user_score <=199:
	print("Eligible for Education")
elif user_score <= 180:
	print("Not Eligible")
else:
	print("Score Does not Exist")

'''

"""
You are trying to withdraw money from a Nigeria ATM, 
the Atm has only N1000 notes and you have N10000 in your account
the machine allow withdrawal only if the amount resquest is less or equal to your balance
the user enter the amount

the program should decide: whether to allow the transaction
or deny it with a message: "insufficient funds or invalid amount"


balance = 10000
user_amount = float(input("Enter amount to withdraw:\n>>"))

if user_amount % 1000 !=0:
	print("You can only 1k notes")
elif user_amount > balance:
	print("insufficient balance")
elif user_amount < 1000:
	print("The least amount you will withdrawal is 1000")
else: 
	balance = balance  - user_amount
	account_summary = {
			"AcountBalance": 10000,
			"userWithdrawal": user_amount,
			"UserBalanceafterwithdral": balance
	}
	print(f"Amount withdraw: {user_amount} And Balance in the account: {balance}")
	print(account_summary)

	"""
