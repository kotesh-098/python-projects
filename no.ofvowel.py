a=input("enter the text: ").lower()
vowels =('a','e','i','o','u')
count = 0
for char in a:
    if char in vowels:
        count +=1
print(f"number of vowels: {count}")