from google import genai

client = genai.Client()

history = []   # the conversation so far
model = "gemini-3.5-flash" # LLM Model
question = ""

while True:
    question = input("You (Type 'quit' to stop): ")
    if question == "quit":
        break

    history.append({"role": "user", "parts": [{"text": question}]})

    response = client.models.generate_content(
        model=model,
        contents=history,
    )

    print("AI:", response.text)

    history.append({"role": "model", "parts": [{"text": response.text}]})

print(history)