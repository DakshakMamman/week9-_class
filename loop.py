'''
for i in range(1, 100):
    print(f"{i}*{i}={i*i}")

#while loop
count = 1
while True:
    if count <= 100:
        print(f"{count}*{count}={count * count}")
        count +=1
    break


for i in range("ALPHABET"):
    print(i)
'''

students = {
        "Tom":{"department": "sociology", "score":[50, 20, 30]},
        "Jerry":{ "department": "Criminology", "score":[30, 10, 80]},
        "mimi":{"department": "Anthropology", "score": [45, 30, 20]}
}

for student, mark in students.items():
    total_score = sum(mark["score"])
    average_score = total_score / len(mark["score"])
    print(total_score)
    print(average_score)

    #print(student)
   # print(students[student]["department"])
#for key, value in students.items():
   # print(key)
   # print(values)
   # print(f"{key}:{value}")

#  print(student)



"""
Task 2: Smart Restaurant Discount System

You are helping a restaurant in Jos implement an automated discount system for their weekend promo.

The rules are:
1. Customers with a loyalty card get a 10% discount.
2. If the customer's order amount is above 20,000 NGN:
    - Loyalty card holders get an additional 5% discount.
    - Non-loyalty card holders get a free soft drink instead.
3. Students (verified with student ID) get an extra 5% discount on top of whatever they qualify for.

Customer data is stored in a dictionary like this:

customer = {
    "name": "Godiya",
    "order_amount": 25000,
    "loyalty_card": True,
    "is_student": False
}

Write a nested if-else block that:
1. Calculates the final discount or freebie for the customer.
2. Stores the result in a dictionary called `order_summary`.
3. Prints out a summary for the cashier.
"""

customer = {
    "name": "Godiya",
    "order_amount": 20000,
    "loyalty_card": True,
    "is_student": False
}

discount = 0
freebie = None
amount = customer["order_amount"]

if customer["loyalty_card"]:
    discount += 10
    if amount > 20000:
        discount += 5
if customer["is_student"]:
    discount += 5

discount_amount = (discount / 100) * amount
final_amount = amount - discount_amount

order_summary = {
    "customer_name": customer["name"],
    "original_amount": amount,
    "total_discount_percent": discount,
    "discount_amount": discount_amount,
    "final_amount": final_amount,
    "freebie": freebie
}

# Print summary
print(f"\nOrder Summary for {order_summary['customer_name']}")
print(f"Original Amount: {amount:,.2f}")
print(f"Total Discount: {discount}% {discount_amount:,.2f}")
print(f"Final Amount to Pay: {final_amount:,.2f}")
