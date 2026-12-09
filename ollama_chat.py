# ollama_chat.py - chat with a local AI model (Ollama), with memory,
# a standing instruction, and a timing line after every reply.
#
# Before running:
#   1. Ollama is installed and running (https://ollama.com)
#   2. The model is downloaded:   ollama pull llama3.2
#   3. The library is installed:  pip install ollama   (with .venv active)
#
# Run:  python ollama_chat.py      (type 'quit' to stop)

from datetime import date

import ollama

MODEL = "llama3.2:1b"      # try "llama3.2:1b" for a smaller, faster (but weaker) model

# Python gives the AI today's date, because the AI has no clock of its own.
today = date.today().strftime("%A, %d %B %Y")

# The whole conversation so far. It is sent to the AI on every turn,
# because the AI itself remembers nothing between requests.
# The first message (role "system") is a standing instruction.
messages = [
    {
        "role": "system",
        "content": (
            "You are a patient Python tutor. "
            f"Today's date is {today}. "
            "Answer in at most two short sentences."
        ),
    }
]


def to_seconds(nanoseconds):
    """Ollama reports times in nanoseconds; convert to seconds."""
    return nanoseconds / 1_000_000_000


while True:
    question = input("You (type 'quit' to stop): ")
    if question == "quit":
        break

    messages.append({"role": "user", "content": question})

    try:
        response = ollama.chat(model=MODEL, messages=messages)
    except Exception as error:
        # Usually: Ollama is not running, or the model is not downloaded yet
        print("Could not get a reply:", str(error)[:200])
        messages.pop()      # remove the question that got no answer
        continue

    answer = response["message"]["content"]
    print("AI:", answer)

    # Timing: reading = AI reads the conversation, writing = AI produces the answer
    reading = to_seconds(response["prompt_eval_duration"])
    writing = to_seconds(response["eval_duration"])
    speed = response["eval_count"] / writing if writing else 0
    print(f"(reading {reading:.1f}s, writing {writing:.1f}s, {speed:.1f} tokens per second)")

    messages.append({"role": "assistant", "content": answer})