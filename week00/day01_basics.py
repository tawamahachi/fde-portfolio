# Week 0, Day 1: your first Python program
# Run it from the FDE folder with:  python week00\day01_basics.py

# 1) VARIABLES = labelled boxes. You put a value in a box and give the box a name.
name = "Future FDE"
hours_per_day = 2
print("Hello,", name)
print("I study", hours_per_day, "hours a day")

# 2) LISTS = a row of boxes, kept in order.
spam_words = ["free", "winner", "prize", "click"]

# 3) LOOPS = "do this for every item in the row".
for word in spam_words:
    print("Watch out for the word:", word)

# 4) FUNCTIONS = a little machine. Something goes in, something comes out.
def shout(text):
    return text.upper() + "!"

print(shout("i can code"))


# 5) YOUR TURN: a tiny spam detector (in Week 1 we'll build a real, smart one)

def looks_like_spam(message):
    for word in spam_words:
        if word in message.lower():
            return True
    return False

 


# Checks: if your function works, the program prints "All checks passed".
assert looks_like_spam("You are a WINNER! Claim your free prize") == True
assert looks_like_spam("See you at lunch tomorrow?") == False
assert looks_like_spam("Click here now") == True
print("All checks passed. You just wrote your first AI-ish rule!")
