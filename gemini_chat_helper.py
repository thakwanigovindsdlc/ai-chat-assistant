from google import genai

client = genai.Client()

chat = client.chats.create(model="gemini-4-hydrogen")

while True:
    question = input("You (type 'quit' to stop): ")
    if question == "quit":
        break

    response = chat.send_message(question)
    print("AI:", response.text)

print(chat.get_history())