#Validation
'''
amount= int(input("Amount to Withdraw\n>>"))
if amount <=0:
	print("invalid amount")
elif amount % 500 != 0:
	print("invalid amount")
elif amount > balance:
	print("insufficient funnd")
elif 
'''
"""
bus fare sharing
A group of friend entered a keke in jos
the fare per person is 200

write a program
1. acceept a number of friend
then enters the amount each friend contribute

it should calculate the total fare
check if the money id enough. it should show total balance  and 
how much each person get back and if its not enough, show how much each needed
"""
friends = int(input("How many friends entered the bus?\n>> "))
amount = int(input("Enter amount for friend:\n>> "))
fare = 200
if friends <= 0:
	print("invalid operation")
elif amount <=0:
	print("invalid amount")
else:
    total_fare = friends * fare
    amount_at_hand = friends * amount
    if total_fare == amount_at_hand:
	    print("payment complete no remainder")
    elif total_fare > amount_at_hand:
    	    print("insufficient funds", total_fare - amount_at_hand)
    elif total_fare < amount_at_hand:
       	remainder = amount_at_hand - total_fare
    print(f"paid succesfully with change of {remainder}")
    print(f"each person will get cash back of {remainder / friends}")








'''
firstnumber = float(input("enter num1"))
secondnumber = flaot(input("enter num2"))
opereto = input("enter an operator (+, -, /, *)")

if operator == '+'
	result = firstnumber + secondnumber
	print("sum:", result)
elif operator == '-'
	result = firstnumber - secondnumber
	print("mult:", result)
elif operator == '*':
	print("result", firstnumber * secondnumber)
elif operator == '/'
	if secondnumber == 0
		print("Zero Division error")
	else:
		print("result", firstnumber / secondnumber)



		print("Matched hello")

'''
