#accept a hyphen-separated sequence of words as input and print the sorted words
#input:green-red-back-white
#output:black-green-red-white

iteams=[n for n in input("enter the string:").split("-")]
iteams.sort()
print("-".join(iteams))