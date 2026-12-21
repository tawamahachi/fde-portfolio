# Week 0, Day 6: your first real LLM call (DeepSeek)
# Run it from the FDE folder (with (.venv) on) with:  python week00\day06_hello_llm.py

import os
import sys
from types import SimpleNamespace

import openai
from dotenv import load_dotenv

# 1) SECRETS: load_dotenv() reads your .env file and puts DEEPSEEK_API_KEY into the environment.
#    The key is NEVER written in the code, so the code is safe to put on GitHub.
load_dotenv()

# DeepSeek speaks the same "language" as OpenAI's API, so we use the openai package
# and just point it at DeepSeek's address. Many AI companies copy this format.
BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-flash"
PRICE_PER_MILLION = {"input": 0.30, "output": 1.20}   # USD, peak price for deepseek-flash (Dec 2026). Off-peak is half.


# 2) The answer comes back as a list of "choices", each with a "message" inside.
#    Just like Day 4: check the shape before you trust it.
def get_text(response):
    # TODO(human): return the answer text from the first choice's message, or "" if there is none.
    if not response.choices:
        return ""
    message = getattr(response.choices[0], "message", None)
    if not message:
        return ""
    content = getattr(message, "content", None)
    return content if content is not None else ""


# Check get_text with FAKE responses first, so mistakes cost $0.
def fake(choices):
    return SimpleNamespace(choices=choices)

def fake_choice(content):
    return SimpleNamespace(message=SimpleNamespace(content=content, reasoning_content="Let me think..."))

assert get_text(fake([fake_choice("Hello world")])) == "Hello world"
assert get_text(fake([])) == ""                  # no choices at all
assert get_text(fake([fake_choice(None)])) == "" # a message with no text
print("get_text checks passed. Now asking the real model...\n")


# 3) THE CALL: a system prompt (the AI's job description) + your message.
api_key = os.environ.get("DEEPSEEK_API_KEY")
if not api_key:
    sys.exit("No DEEPSEEK_API_KEY found. Copy .env.example to .env and paste your key in it.")

try:
    client = openai.OpenAI(api_key=api_key, base_url=BASE_URL)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a friendly tutor. Keep answers short and simple."},
            {"role": "user", "content": "Explain what a Forward Deployed Engineer does, in 3 short sentences, to an 8-year-old."},
        ],
    )
except openai.AuthenticationError:
    sys.exit("Your API key was refused. Check the key in your .env file.")
except openai.RateLimitError:
    sys.exit("Too many requests right now. Wait a minute and try again.")
except openai.APIStatusError as e:
    if e.status_code == 402:
        sys.exit("Your DeepSeek balance is empty. Top up at platform.deepseek.com.")
    sys.exit(f"The API had a problem ({e.status_code}). Try again later.")
except openai.APIConnectionError:
    sys.exit("Couldn't reach DeepSeek. Check your internet connection.")
except openai.OpenAIError as e:   # anything else from the openai package
    sys.exit(f"Setup problem: {e}")

# 4) Read the answer safely. This model "thinks" first; its thinking comes back separately.
thinking = getattr(response.choices[0].message, "reasoning_content", None) or ""
print(f"(It thought for {len(thinking)} characters before answering.)\n")
print(get_text(response))

# 5) COST: every call is paid by the token (about ¾ of a word). FDEs always know what their AI costs.
usage = response.usage
cost = (usage.prompt_tokens * PRICE_PER_MILLION["input"] + usage.completion_tokens * PRICE_PER_MILLION["output"]) / 1_000_000
print(f"\nTokens in: {usage.prompt_tokens}, tokens out: {usage.completion_tokens}, estimated cost: ${cost:.6f}")
