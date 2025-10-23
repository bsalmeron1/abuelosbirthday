# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.\n")

# Get two numbers from the user and ask for their name to personalize the experience

#inputs functions alwas returns a string#input function allows us to promt the user for information


horses= input("How many horses do you have?:")
print(f"You have {horses} horses")


farts=int(input("How many times did you fart?:"))
print(f"You farted {farts} times today")

num1=int(input("Give me a number:"))
num2=int(input("Give me a second number:"))
print(f"You farted {farts} times today and the sum of your digits are {num2} and {num1}")

print(num1+num2)



# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings