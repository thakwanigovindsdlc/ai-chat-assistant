from google import genai

client = genai.Client()

model = "gemini-3.5-flash"
contents = "Explain what a variable is in Python, in two sentences."
response = ""
while True:
    contents = input("You: (Type Quit to stop) ")
    if contents == "quit":
        break
    else: 
        response = client.models.generate_content(
            model=model,
            contents=contents,
        )
        print(response.text)



