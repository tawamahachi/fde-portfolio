# Week 0, Day 3: pandas = Excel inside Python
# Run it from the FDE folder (with your .venv switched on) with:  python week00\day03_pandas.py

import pandas as pd   # "import" = borrow a toolbox someone else built. "as pd" = give it a short nickname.

# 1) A DataFrame is a table: rows (one per ticket) and columns (customer, channel, ...).
df = pd.read_csv("week00/data/tickets.csv")
print(df.head())                      # peek at the first 5 rows
print("Rows, columns:", df.shape)

# 2) Pick ONE column (gives you a list-like "Series").
print("Customers:", df["customer"].unique())

# 3) Filter rows = "show me only the rows where ...". Like the filter button in Excel.
open_tickets = df[df["resolved"] == False]
print("Open tickets:", len(open_tickets))

# 4) Quick maths on a column.
print("Average minutes to reply:", round(df["minutes_to_reply"].mean(), 1))

# 5) Group by = sort tickets into piles, then count each pile.
print(df.groupby("customer")["id"].count())


# 6) YOUR TURN: which channel (email / chat / phone) is slowest to reply ON AVERAGE?
#    This is a real question a customer's support manager would ask you.
def slowest_channel(df):
    channel_averages = df.groupby("channel")["minutes_to_reply"].mean()
    return channel_averages.idxmax()


assert slowest_channel(df) == "email"
print("Slowest channel:", slowest_channel(df))
print("All checks passed. You just answered a real business question with data!")
