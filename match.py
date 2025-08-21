'''
name = "Lere"
match name:
    case "mamman":
        print("is not the name")
    case "Lere":
        print("funny you")
    case "lere":
        print("correct name")
'''

#calculator using match
'''
first_number = float(input("Enter First Number\n>>"))
operation = input("operator (e,g +,-,*,/,**,%,//)\t")
second_number = float(input("Enter second number\n>>"))
match operation:
    case "+":
       print("Result", first_number + second_number)
    case "-":
       print("Result", first_number - second_number)
    case "*":
       print("Result", first_number * second_number)
    case "/": 
        if second_number > 0:
            print("Result", first_number / second_number)
        else:
            print("Zero Division Error")
    case "**":
        print("Result", first_number ** second_number)
    case "%":
        print("Result", first_number % second_number)
    case "//":
        print("Result", first_number // second_number)
    case _:
        print("invalid Operation")
'''
'''
first_number = float(input("Enter First Number\n>>"))
operation = input("operator (e,g add,minus,mult,div,expon,modul,floordiv)\t").lower()
second_number = float(input("Enter second number\n>>"))
match operation:
    case "add":
        print("sum", first_number + second_number)
    case "minus":
        print("Result", first_number - second_number)
    case "mult":
        print("Result", first_number * second_number)
    case "div" if second_number > 0:
        print("Result", first_number / second_number)
    case "expon":
        print("Result", first_number ** second_number)
    case "modul":
        print("Result", first_number % second_number)
    case "floordiv":
        print("Result", first_number // second_number)
    case "_":
        print("Invalid Operation")
	


'''
'''
number_days = int(input("enter number\t"))
if number_days in [1,2,3,4,5,6,7]:
    match number_days:
        case 1:
            print("Sunday")
        case 2:
            print("Monday")
        case 3:
            print("Tuesday")
        case 4:
            print("Wednesday")
        case 5:
            print("Thursday")
        case 6:
            print("Friday")
        case 7:
            print("Saturday")
else:
	print("No. out of range")

'''
student_name = input("input student name:\t")
student_score = float(input("enter score\t"))
student_db = {
	"name": student_name,
	"score": student_score
}

match student_db:
	case {"name": student_name, "score": student_score}:
		if student_db["score"] >= 70 and student_db["score"] <= 100:
			grade = "A"
			print(f"Name: {student_name} and Your Grade{grade}")
	case {"name": student_name, "score": student_score}:
		if student_db["score"] >= 60 and student_db["score"] <= 69:
			grade = "B"
			print(f"Name: {student_name} and Your Grade {grade} ")
	case {"name": student_name, "score": student_score}:
		if student_db["score"] >=0 and student_db["score"] <= 59:
			grade = "Fail"
			print(f"Name: {student_name} and Your Grade {grade}")
	case"_":
		print("invalid score")
print(student_db)

