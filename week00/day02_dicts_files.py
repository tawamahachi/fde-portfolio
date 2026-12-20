# Week 0, Day 2: dictionaries, if/else, and reading files
# Run it from the FDE folder with:  python week00\day02_dicts_files.py

# 1) DICTIONARIES = a labelled drawer cabinet. Each drawer has a LABEL (key) and STUFF inside (value).
#    Customer data, API answers from an LLM, JSON... they all look like this.
ticket = {"customer": "Acme Ltd", "problem": "app is down", "angry": True}
print("Customer:", ticket["customer"])   # open the drawer labelled "customer"
ticket["priority"] = "unknown"           # add a new drawer
print(ticket)

# 2) IF / ELIF / ELSE = a fork in the road. The computer takes the first road whose sign is True.
if ticket["angry"] and "down" in ticket["problem"]:
    ticket["priority"] = "urgent"
elif ticket["angry"]:
    ticket["priority"] = "high"
else:
    ticket["priority"] = "normal"
print("Priority:", ticket["priority"])

# 3) FILES = reading a notebook, one line at a time.
#    "with" opens the notebook and closes it for you when you're done.
with open("week00/data/messages.txt") as f:
    lines = [line.strip() for line in f]   # .strip() removes the invisible "new line" at the end
print("I read", len(lines), "messages")


# 4) YOUR TURN: count how many times each word appears across ALL messages.
#    Example: ["free gift", "free lunch"]  ->  {"free": 2, "gift": 1, "lunch": 1}
def count_words(lines):
    counts = {}
    for line in lines:
        words = line.lower().split()  # split the line into words, and make them lowercase
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1
    return counts


counts = count_words(lines)
assert count_words(["free gift", "free lunch"]) == {"free": 2, "gift": 1, "lunch": 1}
assert count_words(["Free FREE free"]) == {"free": 3}
assert counts["lunch"] == 2
print("Top words:", sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:5])
print("All checks passed. You just built a word counter, the first step of machine learning!")
