#Program to add natural numbers
#Sum = 1+2+3+...+n

#Take the input from the user
n = int(input('Enter number: '))

#Initialize sum and counter
sum = 0
i = 1

while i <= n:
    sum = sum + i
    i = i + 1 #update counter


#print the sum
print("The sum is", sum)


