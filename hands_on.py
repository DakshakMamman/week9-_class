'''
Question 1
Create a varaible password, prompt the user for a password, create another variable comfirm_password, 
when the user enter password it will asked him comfirm password, 
when it match,tell the user password match, else password mismatch 


password = input("enter password\n>>")
comfirm_password= input("comfirm password\n>>")
if comfirm_password == password:
	print("password match")
else:
	print("password mismatch")

'''


'''
question 2
promt a user for two numbers, add the numbers and print the result

question 3
create an empty list call score and store the result of question 2 

score = []
first_number = float(input("first number\n>>"))
second_number = int(input("second number\n>>"))

result = first_number + second_number
print(result)

score.append(result)
print("Score =",score)

'''
'''
create a key and value pair variable call student, 
add one student record a student should have the following data
name,level:100, score:70
student = {}
student1= {
	"name": "Joe",
	"level": 100,
	"score": 70
	}

student.update({ "name": "Joe", "level": 100,  "score": 70 })
print(student)
student["score"] += 10
print(student)
'''
'''
user_score = int(input("Enter score\n>>"))

if user_score >= 70 and user_score <= 100:
	print("Grade A")
elif user_score >= 60 and user_score <= 70:
	print("Grade B")
elif user_score >=50 and user_score <= 59:
	print("Grade C")
elif user_score >= 45 and user_score <= 49:
	print("Grade D")
elif user_score >= 40 and user_score <=44:
	print("Grade E")
elif user_score >=0 and user_score <=39:
	print("fail")
else:
	print("invalid input")
'''



