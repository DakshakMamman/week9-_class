'''
What is “Problem Solving”
At its core, problem solving in computer science means:
Breaking down a complex problem into smaller steps, then using logic and programming to solve it.
It’s what you do every time you write code — but it's not just about coding. It includes thinking, planning, structuring, and then implementing.

| Step                             | Description                                                                                         |
| -------------------------------- | --------------------------------------------------------------------------------------------------- |
| 1. **Understand the Problem**    | Know exactly what is being asked. What are the inputs? What are the outputs? Are there constraints? |
| 2. **Break It Down (Decompose)** | Divide the problem into smaller sub-problems or logical steps.                                      |
| 3. **Design a Solution**         | Choose algorithms or methods to solve each part. Use flowcharts, pseudocode, etc.                   |
| 4. **Implement the Solution**    | Write code using a programming language (like Python or JavaScript).                                |
| 5. **Test and Improve**          | Check if the solution works with different inputs. Debug and optimize it.                           |


  💡 Example: A Simple CS Problem
Problem: Write a program to find the largest number in a list.

Problem Solving Steps:
Understand:
Input: A list of numbers.
Output: The largest number in the list.
Break It Down:
Loop through the list.
Keep track of the maximum.
Design: Use a loop and a variable to store the current maximum.
Implement:

'''

numbers = [3, 10, 6, 2]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print("The largest number is:", max_num)


num= [101,2,30,4,5,6]

least_num = num[0]
for nums in num:
	if nums < least_num:
		least_num = nums
print(least_num)


secret_number = [1, 2, 3, 4, 5, 6]
user = int(input("Enter secret number: "))
for number in secret_number:
    if user == number:
        print("Immunity")
        break 
else:
    print("Better Luck next time")

