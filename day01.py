# example-1
# personal details
x = "Devdutt"
y = "devduttpadikkal@gmail.com"
z = 9876543210
print("Name:", x)
print("Email:", y)
print("Phone:", str(z))

# Example-2
# Read and print square and cube of number
num1 = int(input("Enter a number:"))
print("Your input number is:", str(num1))
num1 = int((input("Enter a number:")))
print("Square:", float(num1)*float(num1))
print("Cube:", float(num1)*float(num1)*float(num1))

# example-3
# Read item number, rate and quantity
item_no = int(input("Enter item number:"))
rate = float(input("Enter rate:"))
quantity = int(input("Enter quantity:"))
costprice = float(rate) * float(quantity)
discount = float(costprice) * float(10/100)
selling_price = float(costprice) - float(discount)
print("Item number:", str(item_no))
print("Rate:", str(rate))
print("Quantity:", str(quantity))
print("Cost Price:", str(costprice))
print("Discount:", str(discount))
print("Selling Price:", str(selling_price))

# example-4
# Read birth year
nnum1 = int(input("Enter your birth year:"))
age = float(2026-nnum1)
print(age)
nnum1 = input("Press any key to continue...")

# example-5
# age calculation
nnum1 = int(input("Enter your birth year:"))
age = float(2026-nnum1)
if age >= 60:
    print("Senior citizen")
else:
    print("You are not a senior citizen")

#ASSIGNMENTS 
#assignment-1
#Find the area of circle
radius = float(input("Enter the radius of the circle:"))
area = 3.14 * radius * radius
print("Area of the circle is:", str(area))

#assignment-2
#Find the diameter of circle
radius = float(input("Enter the radius of the circle:"))
diameter = 2 * radius
print("Diameter of the circle is:", str(diameter))

#assignment-3
#Find the are a triangle
base = float(input("Enter the base of the triangle:"))
height = float(input("Enter the height of the triangle:"))
area = 0.5 * base * height
print("Area of the triangle is:", str(area))

#assignment-4
#Find SQ and CUBE of any inputted number
num1 = int(input("Enter a number:"))
print("Your input number is:", str(num1))
print("Square:", num1 * num1)
print("Cube:", num1 * num1 * num1)

#assignment-5
#Find the greatest and smallest of 3 numbers
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
num3 = int(input("Enter third number:"))
greatest = max(num1, num2, num3)
smallest = min(num1, num2, num3)
print("Greatest number is:", str(greatest))
print("Smallest number is:", str(smallest))

#assignment-6
#Read rollno, name,, 6 subject marks, find total, avg, and find result (avg>40 pass else fail)
rollno = int(input("Enter your roll number:"))
name = input("Enter your name:")
marks = []
for i in range(6):
    mark = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)
total = sum(marks)
avg = total / 6
if avg > 40:
    result = "Pass"
else:
    result = "Fail"
print("Roll Number:", str(rollno))
print("Name:", name)
print("Total Marks:", str(total))
print("Average Marks:", str(avg))
print("Result:", result)

#Repeaat the avove prg with multiple if 
if avg >= 30:
    result = "Pass"
elif avg > 50:
    result = "First class"
elif avg > 60:
    result = "Second class"
elif avg > 70:
    result = "Third class" 
elif avg > 80:
    result = "Distinction" 
else:
    result = "Fail"

#Swap 2 numbers
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
temp = a
a = b
b = temp
print("After swapping:")
print("First number:", str(a))
print("Second number:", str(b))
print("After swapping using tuple unpacking:")
a, b = b, a
print("First number:", str(a))
print("Second number:", str(b))

#Pattern-1 for loops
for i in range(0,5):
    for j in range(0,i+1):
        print("*", end="")
    print("\r")
    
#pattern-2
for i in range(4, -1,-1):
        for j in range(0, i+1):
         print("* ",end="")
        print("\r")

#example for 