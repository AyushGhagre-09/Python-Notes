# frequency of each number
numbers = [10, 20, 10, 30, 20, 10]

freq = {}

for num in numbers:
    freq[num]=freq.get(num,0)+1

print("Freqeuncy of Each Number is :",freq)
