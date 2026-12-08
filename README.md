# AI Chat Assistant: Talking to an AI Model from Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=googlegemini&logoColor=white)
![Editor](https://img.shields.io/badge/Editor-VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)
![Style](https://img.shields.io/badge/Learning%20style-Hands--on-orange)
![Status](https://img.shields.io/badge/Status-In%20progress-yellow)
![Last commit](https://img.shields.io/github/last-commit/thakwanigovindsdlc/ai-chat-assistant)

Project 1 of my journey from C# developer to AI engineer. Three small programs that show, step by step,
how a chat with an AI really works, using Google's free Gemini API.

The Python basics behind this project live in a separate repo:
[ai-engineer-journey](https://github.com/thakwanigovindsdlc/ai-engineer-journey).

---

## ⚡ Quick links

| Link | What you'll find |
|---|---|
| 💡 [The big idea](#the-big-idea) | Why an AI "forgets" and how chat apps fix it |
| 🧪 [The three programs](#the-three-programs) | What each file does and what it teaches |
| 🛠️ [Setup](#setup) | From a fresh folder to a working run |
| 🧯 [Common problems](#common-problems-and-fixes) | Real errors I hit, and the fixes |
| 🔐 [API key safety](#never-commit-your-api-key) | Keeping your key out of GitHub |

---

## What's in this repo

| File | What it does |
|---|---|
| `gemini_first.py` | A chat loop where every question stands alone. **No memory.** |
| `gemini_memory.py` | The same loop, but it keeps the conversation in a list. **Manual memory.** |
| `gemini_chat_helper.py` | The same chat using the library's built-in chat helper. **Automatic memory.** |
| `requirements.txt` | The libraries this project needs |
| `.gitignore` | Keeps the virtual environment and secrets out of GitHub |

---

## The big idea

An AI model **has no memory**. Each time your code sends it a request, it sees only the text in
that one request. It doesn't remember your earlier question, or that you've talked before.

Chat apps *look* like they remember because they send the **whole conversation again** with every new message:

```
you type a message
      ↓
code adds it to the conversation list
      ↓
code sends the WHOLE list to the AI
      ↓
AI replies  →  code adds the reply to the list  →  repeat
```

That list of past messages is called the **context**. Everything else in a chatbot is built on this loop.

---

## The three programs

### 1. `gemini_first.py`: no memory

Every question is sent on its own.

```python
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=question,
)
print(response.text)
```

Sample run:

```
You: Hi, my name is Ravi
Hello Ravi! Nice to meet you. How can I help you today?
You: what is my name?
I don't know your name yet! ...
```

**What it teaches:** one request has no idea about the previous one.

### 2. `gemini_memory.py`: memory you manage yourself

The conversation lives in a list of dictionaries, and the whole list is sent each time.

```python
history.append({"role": "user", "parts": [{"text": question}]})

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=history,
)

history.append({"role": "model", "parts": [{"text": response.text}]})
```

Sample run:

```
You: Hi, my name is Ravi
AI: Hello Ravi! It's great to meet you. How can I help you today?
You: what is my name?
AI: Your name is Ravi!
```

**What it teaches:**
- Gemini calls your role `"user"` and the AI's role `"model"` (other providers say `"assistant"`).
- You have full control: you can trim old messages, edit them, or save the list to a file.
- The list grows with every turn, so each request gets bigger.

### 3. `gemini_chat_helper.py`: let the library do the bookkeeping

```python
chat = client.chats.create(model="gemini-3.5-flash")

response = chat.send_message(question)
print("AI:", response.text)
```

**What it teaches:** the chat object holds the history for you. It's shorter, but you can't easily trim,
edit, or save old messages. Under the hood it still sends the whole conversation each time.

---

## Setup

Assumes Python and VS Code are already installed. If not, the steps are in the
[Python learning repo](https://github.com/thakwanigovindsdlc/ai-engineer-journey).

### Step 1: Get the code
```
git clone https://github.com/thakwanigovindsdlc/ai-chat-assistant.git
cd ai-chat-assistant
```

### Step 2: Create a private space for libraries (virtual environment)
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
You should see `(.venv)` at the start of the terminal line.

### Step 3: Install the libraries
```
pip install -r requirements.txt
pip show google-genai
```
The `Location:` line should contain `.venv`.

### Step 4: Get a free Gemini API key
Create one in [Google AI Studio](https://aistudio.google.com/). An API key is a secret text that
tells Google who is calling.

### Step 5: Give the key to your terminal

Store it as an **environment variable**, a named setting kept outside your code:

| System | Command |
|---|---|
| Windows PowerShell | `$env:GEMINI_API_KEY = "your-key-here"` |
| Mac / Linux | `export GEMINI_API_KEY="your-key-here"` |

This lasts only for the current terminal window. Run it again if you open a new terminal.

### Step 6: Run a program
```
python gemini_first.py
python gemini_memory.py
python gemini_chat_helper.py
```
Type `quit` to stop.

---

## What I learned

- An AI model is a service on the internet: you send text, you get text back.
- It is **stateless**, meaning it keeps nothing between requests. Memory is something *your code* adds.
- Memory is just a list of messages that you send again every time.
- The AI has no clock. When it said "1 May 2024", that was a guess. It only knew the real date after I told it.
- Longer conversations mean bigger requests, which means slower replies and more of the free allowance used.
- Real apps expect the AI call to fail sometimes, so they wrap it in `try` / `except`.

---

## Common problems and fixes

| Problem | Cause and fix |
|---|---|
| `TypeError: 'module' object is not callable` | Typo: `genai.client()` should be `genai.Client()` with a capital C. |
| `429 RESOURCE_EXHAUSTED` ("requests per day limit exceeded on Free Tier") | The free tier has a daily request limit per model. My error showed 20 per day for one model, but limits change. Wait, or try another model. |
| `503 UNAVAILABLE` ("high demand") | Google's servers are busy. Not your code. Try again later. |
| Model not found / not available | Model names change often. Check the available models in Google AI Studio and update the `model=` line. |
| Key not found or authentication error | The environment variable only lasts for one terminal window. Set it again in the terminal you're using. |
| `pip show` points outside `.venv` | The environment wasn't active when you installed. Activate it and install again. |

---

## Never commit your API key

- Never write the key inside a `.py` file.
- Never upload it to GitHub, paste it in screenshots, or share it in chats.
- Keep it in an environment variable, or in a `.env` file that is listed in `.gitignore`.
- If a key is ever exposed, delete it in Google AI Studio and create a new one.

---

## Next steps

- [ ] Give the AI standing instructions (for example, "you are a patient Python tutor")
- [ ] Insert today's date automatically with Python's `datetime`
- [ ] Add `try` / `except` so a busy server shows a message instead of crashing
- [ ] Trim old messages so long chats stay small
- [ ] Next project: a document Q&A bot