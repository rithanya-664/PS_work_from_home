# Given a list of integers, print the sum of numbers between two integers a and b. Assume a < b
# 	Input
# 	Array = [4, 1, 4, 8, 2, 4, 10, 1]
# 	a = 3
# 	b = 7
	
# 	Numbers between 3 and 7 are 4, 4, 4
# 	Answer is 4 + 4 + 4 = 12
# 	Output: 12 [5 marks]


def sum(a,b,arr):
    total=0
    for i in range(len(arr)):
        if a < arr[i] < b:
            total=total+arr[i]
    print(total)

sum(3,7,[4, 1, 4, 8, 2, 4, 10, 1]) 