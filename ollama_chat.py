# ollama_chat.py - the same chat with memory, but the AI runs on MY OWN computer.
#
# Before running:
#   1. Ollama is installed and running (https://ollama.com)
#   2. The model is downloaded:   ollama pull llama3.2
#   3. The library is installed:  pip install ollama   (with .venv active)
#
# Run:  python ollama_chat.py      (type 'quit' to stop)

import ollama
from datetime import date

today = date.today().strftime("%A, %d %B %Y")
MODEL = "llama3.2"      # change this to try another downloaded model (llama3.2:1b) this may work faster

# The whole conversation so far. It is sent to the AI on every turn,
# because the AI itself remembers nothing between requests.
messages = [
    {
        "role": "system",
        "content": f"You are a patient Python tutor. Today's date is {today}. Answer in at most two short sentences.",
    }
]

def to_seconds(nanoseconds):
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
    # seconds = response["total_duration"] / 1_000_000_000
    print("AI:", answer)
    print(
        f"(load {to_seconds(response['load_duration']):.1f}s, "
        f"reading {to_seconds(response['prompt_eval_duration']):.1f}s, "
        f"writing {to_seconds(response['eval_duration']):.1f}s)"
    )
    print(f"({to_seconds(response['prompt_eval_duration']):.1f} seconds, {response['eval_count']} tokens)")
    messages.append({"role": "assistant", "content": answer})