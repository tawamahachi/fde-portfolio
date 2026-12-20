# Week 0, Day 4: default values, errors (try/except), and JSON
# Run it from the FDE folder (with (.venv) on) with:  python week00\day04_json_errors.py

import json

# 1) DEFAULT VALUES = "if you don't tell me, I'll assume this".
def make_ticket(customer, priority="normal"):
    return {"customer": customer, "priority": priority}

print(make_ticket("Acme Ltd"))      # priority is "normal" by default
print(make_ticket("Bolt Co", priority="high"))  # or you can choose

# 2) TRY / EXCEPT = a safety net. "Try this. If it falls, catch it instead of crashing."
try:
    number = int("abc")          # this can't work: "abc" isn't a number
except ValueError:
    number = 0
    print("That wasn't a number, so I used 0 instead")

# 3) JSON = a dictionary written as text, so it can travel between computers (and LLMs!).
text = '{"category": "billing", "urgency": "high"}'
data = json.loads(text)          # text -> dictionary   ("load string")
print("Category:", data["category"])
print("Back to text:", json.dumps(data))   # dictionary -> text ("dump string")

# 4) LLMs are asked to reply in JSON... but sometimes they mess it up.
#    Look at week00/data/llm_replies.txt: some lines are perfect, some are broken.
with open("week00/data/llm_replies.txt") as f:
    replies = [line.strip() for line in f]


# 5) YOUR TURN: turn one LLM reply into a dictionary WITHOUT ever crashing.
#    If the reply is broken, return the safe fallback: {"category": "unknown", "urgency": "normal"}
def parse_reply(text):
    try:
        result = json.loads(text)
        if isinstance(result, dict) and "category" in result and "urgency" in result:
            return result
        else:
            return {"category": "unknown", "urgency": "normal"}
    except json.JSONDecodeError: 
        return {"category": "unknown", "urgency": "normal"}


results = [parse_reply(r) for r in replies]
for reply, result in zip(replies, results):
    print(f"{result['category']:>8} | {reply}")

assert parse_reply('{"category": "login", "urgency": "normal"}') == {"category": "login", "urgency": "normal"}
assert parse_reply('{"category": "billing", "urgency": "low"') == {"category": "unknown", "urgency": "normal"}
assert parse_reply("") == {"category": "unknown", "urgency": "normal"}
assert parse_reply("[1, 2]") == {"category": "unknown", "urgency": "normal"}
assert parse_reply("null") == {"category": "unknown", "urgency": "normal"}
assert parse_reply('{"urgency": "high"}') == {"category": "unknown", "urgency": "normal"}

with open("week00/triaged.json", "w") as f:
    json.dump(results, f, indent=2)          # save all results to a file, nicely spaced
print("All checks passed. Saved", len(results), "results to week00/triaged.json")
