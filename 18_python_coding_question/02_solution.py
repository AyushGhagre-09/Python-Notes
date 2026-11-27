#largest number in a list

numbers = [10, 45, 23, 89, 12]
largest=numbers[0]
for i in range(1,len(numbers)):
    if(numbers[i]>largest):
        largest=numbers[i]

print("Largest Number is : ",largest)

