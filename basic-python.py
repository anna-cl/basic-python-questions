# https://www.linkedin.com/pulse/25-basic-python-coding-questions-mrityunjay-pathak

# # 1. 
# print("Hello, World!")

# 2. Calculate the sum of two numbers entered by the user.

# print("Input num1: ")
# num1 = int(input())
# print("Input num2: ")
# num2 = int(input())
# sum = num1 + num2

# print("Sum is:", sum)

# 3.

# x = float(input("Enter a num: "))
# if x % 2 == 1:
# 	print("Odd")

# elif x % 2 == 0: 
# 	print("Even")

# else:
# 	print("Error")

# #4. factorial of a given number -- version 1, while loop

# n = int(input("Enter a num: "))
# factorialN = 1

# if n == 0 or n == 1:
# 	print("factorial is ", factorialN)
# else:

# 	while n != 1:
# 		factorialN *= n
# 		print("Now factorialN is ", factorialN)
# 		n -= 1
# print("factorial is ", factorialN)

# #4. factorial of a given number -- version 2, recursion

# def factorial(n):
# 	if n == 0 or n == 1:
# 		return 1
# 	else:
# 		return n * factorial(n-1)

# n = int(input("Enter a number: "))
# print("factorial is ", factorial(n))


# 5. Find the largest among three numbers entered by the user.

# n1 = int(input("Enter a number1: "))
# n2 = int(input("Enter a number2: "))
# n3 = int(input("Enter a number3: "))

# print("Largest number is: ", max(n1,n2,n3))


# for x in range(1, 21): # 1 to 20
# 	if x % 2 == 0:
# 		print(x)


# for x in range(2,21, 2):

# 	print(x)


# #6.
# n = int( input("#6 A num "))
# sum = 0
# for x in range(1, n+1):
# 	sum += x
# print(sum)



# 7. 
# def count_vowels(s):
# 	vowels = "aeiouAEIOU"
# 	sum = 0
# 	for char in s:
# 		if char in vowels:
# 			sum += 1
# 	return sum
# 	# return sum(1 for char in s if char in vowels) # cool!

# print("Count vowels ",count_vowels("Hello World"))



#  Remove duplicates from a list.
# ~~~~~~~~~ Good!! ~~~~
# lst = [1, 2, 2, 3, 4, 4, 5]
# #set() is primarily to remove duplicate elements in an array, then becomes a set
# # "set" in math does NOT allow duplicates
# print(set(lst)) 


# #  Convert a string to uppercase.
# s = input("enter a string ")
# print(s.upper(), end=" ")
# print()

# # Calculate the area of a circle with a given radius.
# import math
# radius = 10

# print("circle Area is ", math.pi * radius**2)


# string = "hello world"
# new_string = string.replace('l', '$')
# print(new_string)      


# lst = [10, 25, 7, 30, 15]
# print("Maximum element:", max(lst))


# print(math.sqrt(16), " length: ", len(lst), " power of 3**2: ", 3**2)



#  # Find the common elements between two lists.
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]

# common_elements = list(set(list1) & set(list2))
# mutual_elements = list(set(list1) | set(list2))
# diffs = list((set(list1) ^ set(list2))) # 
# diffs2 = list(set(list1) - set(list2)) # Elements in list1 NOT in list2


# print("common_elements: ", common_elements)
# print("mutual_elements: ", mutual_elements)
# print("notCommon_elements: ", diffs, diffs2)




# # Cumulative Sum of a Range:
# # Printing current and previous number sum in a range(10)
# # Current Number 0 Previous Number 0 Sum: 0
# # Current Number 1 Previous Number 0 Sum: 1
# # Current Number 2 Previous Number 1 Sum: 3
# # ....
# # Current Number 8 Previous Number 7 Sum: 15
# # Current Number 9 Previous Number 8 Sum: 17

# def stateTracking(numbers):
# 	sum = 0
# 	for i in range(numbers):
# 		if(i == 0):
# 			print("Current Number ", i, " Previous Number 0 ", " Sum:", sum)
# 		else:
# 			sum = i + (i -1)
# 			print("Current Number ", i, " Previous Number ", i-1, " Sum:", sum)
			

# stateTracking(10)


# def stateTracking2(n):
# 	print("\nstateTracking2: ")
# 	prevNum = 0
# 	for x in range(n):
# 		currSum = prevNum + x
# 		print("Current Number ", x, " Previous Number ", prevNum, " Sum:", currSum)
# 		prevNum = x

# stateTracking2(10)


def evenChars(str):
	for i in range(len(str)):
		if i % 2 == 0:
			print(str[i])

evenChars("ABCD")


def evenChars2(str):
	evenChars = str[0::2]
	for x in evenChars:
		print(x)

evenChars2("Python")



def strSlicing(str, n):
	print(str[n:])

strSlicing("pynative", 4)



