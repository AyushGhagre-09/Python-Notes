#Count vowels in a string
text = "Operations Executive"
vowels = "aeiou"
count=0

for ch in text.lower():
    if ch in vowels:
        count+=1

print("Total vowel count in string is :",count)