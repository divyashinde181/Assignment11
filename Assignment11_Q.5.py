num=int(input("Enter a number:"))
A=num
reverse=0
while num>0:
    digit = num % 10
    reverse=reverse*10+digit
    num = num // 10
print(reverse)

if (A==reverse):
    print("it is palindrome")
else:
    print("it is not palindrome")