#python program to remove white spaces from a string
import re
text='python    life'
print("original text:",text)
print("without whitespaces:",re.sub(r'\s+','',text))