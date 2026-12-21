# P1 Spam Detector, Step 1: meet the data, and set the bar a real model must beat
# Run it from the FDE folder (with (.venv) on) with:  python p1-spam-detector\01_explore.py

import csv
import pandas as pd

# 1) REAL DATA: 5,000+ text messages, each already labelled "ham" (normal) or "spam" by a human.
#    Labels = the answers in the back of the book. Learning from labelled examples = SUPERVISED learning.
df = pd.read_csv(
    "p1-spam-detector/data/SMSSpamCollection",
    sep="\t", header=None, names=["label", "text"],
    quoting=csv.QUOTE_NONE,          # messages contain " marks; don't treat them as special
)
print("Messages, columns:", df.shape)
print(df["label"].value_counts(), "\n")
print("Three spam examples:")
for text in df[df["label"] == "spam"]["text"].sample(3, random_state=1):
    print("  -", text[:100])


# 2) BASELINE #1: the laziest "model" possible always answers "ham", whatever the message.
def always_ham_accuracy(df):
    is_ham = df["label"] == "ham"
    return is_ham.mean()



# 3) BASELINE #2: your Week 0 rule-based detector, now on real data.
SPAM_WORDS = ["free", "winner", "prize", "click"]

def rule_says_spam(text):
    return any(word in text.lower() for word in SPAM_WORDS)

is_spam = df["label"] == "spam"
rule_pred = df["text"].apply(rule_says_spam)
rule_accuracy = (rule_pred == is_spam).mean()
caught = (rule_pred & is_spam).sum()
false_alarms = (rule_pred & ~is_spam).sum()

lazy = always_ham_accuracy(df)
print(f"\nAlways-ham accuracy:  {lazy:.1%}   (spam caught: 0 of {is_spam.sum()})")
print(f"Week 0 rule accuracy: {rule_accuracy:.1%}   (spam caught: {caught} of {is_spam.sum()}, false alarms: {false_alarms})")

assert 0.85 < lazy < 0.88
print("\nAll checks passed. Any real model now has to beat these two numbers.")
