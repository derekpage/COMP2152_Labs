# Sample Coding Question 01 Week 01
# Derek Page

array = [1, 4, 7, 9]

a = 1
b = 2
c = 3
d = 4

e = a - ((b ** c) // d) + (a % c)

temperature = 32.6

output = "The temperature today is: {temp:.3f} degrees Celsius”"
print(output.format(temp=temperature))

userAge = int(input("Please enter your age\n"))
userAge += 22
output = "Now showing the shop items filtered by age: {age}"
print(output.format(age=userAge))
