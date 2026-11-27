#palindrome or not
text = "madam"
start=0
end=len(text)-1
ispalindrome=True
while(start<end):
    if text[start]!=text[end]:
        ispalindrome=False
        break 
    else:
       start+=1
       end-=1

if ispalindrome:
 print(text," is palindrome")
else:
 print(text,"is not palindrome")