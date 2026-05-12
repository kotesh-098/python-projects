
    # Python program that counts number of uppercase and lowercase letters

def string_test(s):
    d = {"upper_case": 0, "lower_case": 0}

    for i in s:
        if i.isupper():
            d["upper_case"] += 1
        elif i.islower():
            d["lower_case"] += 1

    print("Upper case letters =", d["upper_case"])
    print("Lower case letters =", d["lower_case"])


string_test("This is python life chennal")
