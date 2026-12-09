# AI Chat Assistant: Talking to an AI Model from Python
 
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=googlegemini&logoColor=white)
![Editor](https://img.shields.io/badge/Editor-VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)
![Style](https://img.shields.io/badge/Learning%20style-Hands--on-orange)
![Status](https://img.shields.io/badge/Status-In%20progress-yellow)
 
Project 1 of my journey from C# developer to AI engineer. Small programs that show, step by step,
how a chat with an AI really works: first with Google's free Gemini API in the cloud,
then with Ollama running a model on my own computer.
 
The Python basics behind this project live in a separate repo:
[ai-engineer-journey](https://github.com/thakwanigovindsdlc/ai-engineer-journey).
 
---
 
## ⚡ Quick links
 
| Link | What you'll find |
|---|---|
| 💡 [The big idea](#the-big-idea) | Why an AI "forgets" and how chat apps fix it |
| 🧪 [The programs](#the-programs) | What each file does and what it teaches |
| 🦙 [Run AI on your own computer](#run-ai-on-your-own-computer-with-ollama) | Free, no key, no daily limit, using Ollama |
| ⏱️ [Performance notes](#performance-notes) | What I measured: speed of a 3B and a 1B local model |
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
| `ollama_chat.py` | The same chat with manual memory, but the AI runs **on my own computer** with Ollama. Adds a standing instruction, today's date from Python, and a timing line after every reply. |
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
 
## The programs
 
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
 
### 4. `ollama_chat.py`: the same chat, but the AI runs on my own computer
 
```python
import ollama
 
messages.append({"role": "user", "content": question})
 
response = ollama.chat(model="llama3.2", messages=messages)
answer = response["message"]["content"]
 
messages.append({"role": "assistant", "content": answer})
```
 
**What it teaches:**
- The idea is identical to `gemini_memory.py`: a list of messages, sent in full every time.
- The message format is simpler: `"content"` holds the text directly, and the AI's role is called `"assistant"` (Gemini says `"model"`).
- There is no API key and no daily limit, because the program talks to Ollama running on my own machine.
- The call is wrapped in `try` / `except`, and the question is removed from the list if no answer came back.
- The list starts with a **standing instruction**, a message with the role `"system"` that tells the AI who to be before the chat starts.
- Python reads today's date from the computer's clock and puts it into that instruction, because the AI has no clock.
- After every reply it prints how long the AI spent reading and writing, and the speed in tokens per second.
 
```python
from datetime import date
 
today = date.today().strftime("%A, %d %B %Y")
 
messages = [
    {
        "role": "system",
        "content": f"You are a patient Python tutor. Today's date is {today}. "
                   "Answer in at most two short sentences.",
    }
]
```
 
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
 
## Run AI on your own computer with Ollama
 
[Ollama](https://ollama.com) runs AI models directly on your own machine. There is no API key, no daily
limit, and no cloud AI service involved. The trade-off is speed and quality: they depend on your hardware.
My laptop has 16 GB of RAM and only integrated graphics (no dedicated GPU), so the model runs on the CPU
(`ollama ps` shows `100% CPU`). With the small `llama3.2` model, short answers come back quickly, but longer answers took around 10 seconds, noticeably slower than Gemini.
 
> I installed Ollama directly on Windows instead of using Docker. For one personal PC, the direct
> install is much simpler: no WSL2, no Docker Desktop, no GPU toolkit.
 
### Step 1: Install Ollama
Download the Windows installer from [ollama.com](https://ollama.com) and run it. It doesn't need
administrator rights. Always use the newest installer, because older Windows versions had security
issues in the updater.
 
### Step 2: Check the install
Close and reopen VS Code (or open a fresh PowerShell), then run:
```
ollama --version
```
A version number should appear.
 
### Step 3: Download a small model
```
ollama pull llama3.2
```
This is a download of a couple of GB. If your computer is short on memory or slow, try the smaller
`llama3.2:1b` instead (and change `MODEL` in `ollama_chat.py`).
 
### Step 4: Test it in the terminal first
```
ollama run llama3.2
```
Ask a question, then type `/bye` to leave.
 
### Step 5: Run it from Python
With `(.venv)` active (the `ollama` library is already in `requirements.txt`):
```
pip install -r requirements.txt
python ollama_chat.py
```
 
### Gemini or Ollama?
 
| | Gemini (cloud) | Ollama (local) |
|---|---|---|
| Cost | Free tier with daily limits | Free, no limits |
| API key | Needed | Not needed |
| Internet | Needed for every message | Only to download the model |
| Speed | Fast | Depends on my computer |
| Answer quality | Stronger models | Small models are weaker |
| Where messages go | Sent to Google | Stay on my machine |
 
---
 
## Performance notes
 
Measured on my laptop (16 GB RAM, integrated graphics, CPU only) with the timing line in `ollama_chat.py`.
A **token** is the small chunk of text the AI writes at a time, roughly a word or part of a word.
 
| Model | Writing speed | "explain what a list is in python?" |
|---|---|---|
| `llama3.2` (3 billion parameters) | about 10.5 to 10.8 tokens per second | Clear, accurate, two sentences |
| `llama3.2:1b` (1 billion parameters) | about 19 tokens per second | Clear, accurate, two sentences |
 
What I found:
 
- **Almost all the waiting is the AI writing.** Once the model is in memory, loading takes 0.0 seconds, and reading the conversation takes only 0.1 to 1.3 seconds (it grows slowly as the chat gets longer).
- **Time depends on the length of the answer.** A 14-token reply took 1 to 3 seconds, and a 55-token reply took 12 to 14 seconds on slower runs.
- **The speed was not steady.** In earlier runs the same model ranged from about 4 to 13 tokens per second, so my laptop's CPU speed changes from run to run. The final test, with other programs closed, gave about 10.5.
- **The 1B model was nearly twice as fast** as the 3B model on the same question.
- **A standing instruction such as "answer in at most two short sentences" is the easiest speed-up**, because shorter answers mean less writing.
- **Gemini felt noticeably faster**, because it runs on powerful servers. I haven't measured its tokens per second.
 
---
 
## What I learned
 
- An AI model is a service on the internet: you send text, you get text back.
- It is **stateless**, meaning it keeps nothing between requests. Memory is something *your code* adds.
- Memory is just a list of messages that you send again every time.
- The AI has no clock. When it said "1 May 2024", that was a guess. It only knew the real date after I told it.
- Longer conversations mean bigger requests, which means slower replies and more of the free allowance used.
- Real apps expect the AI call to fail sometimes, so they wrap it in `try` / `except`.
- The same chat idea works with a cloud AI (Gemini) and a local one (Ollama). Only the library and the message format change.
- For a single Windows PC, installing Ollama directly is simpler than Docker.
- A **standing instruction** (the `"system"` role) shapes the AI's behaviour for the whole chat: its role, its tone, and how long its answers are.
- The code, not the user, should provide facts the AI can't know, such as today's date.
- A name can only point to one thing: a variable I called `seconds` replaced my function called `seconds`, which caused `'float' object is not callable`.
- **How you ask matters.** When my question assumed Python has a `var` keyword, `llama3.2` invented details about it. When I asked neutrally, it said there is no such keyword. An AI stating false things confidently is called a *hallucination*.
- A model copies what is in its context: after seeing the same question and answer twice, it repeated the answer word for word.
 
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
| `'ollama' is not recognized` | Windows hasn't picked up the new install yet. Fully close and reopen VS Code (or open a new PowerShell). If it still fails, check that `%LOCALAPPDATA%\Programs\Ollama\ollama.exe` exists and that its folder is on your PATH. |
| Connection error from `ollama_chat.py` | Ollama isn't running, or the model isn't downloaded. Start Ollama, then run `ollama pull llama3.2`. |
| Local replies are very slow | Without a supported graphics card the model runs on the CPU. Close other apps or try `llama3.2:1b`, which wrote about twice as fast on my laptop. |
 
---
 
## Never commit your API key
 
- Never write the key inside a `.py` file.
- Never upload it to GitHub, paste it in screenshots, or share it in chats.
- Keep it in an environment variable, or in a `.env` file that is listed in `.gitignore`.
- If a key is ever exposed, delete it in Google AI Studio and create a new one.
 
---
 
## Next steps
 
- [x] Give the AI standing instructions (done in `ollama_chat.py`)
- [x] Insert today's date automatically with Python's `datetime` (done in `ollama_chat.py`)
- [x] Add `try` / `except` so a busy server shows a message instead of crashing (done in `ollama_chat.py`)
- [x] Measure the speed of a local model, and compare a 3B and a 1B model
- [ ] Add the same standing instruction, date, and error handling to the Gemini programs
- [ ] Measure Gemini's speed and compare it with the local models
- [ ] Trim old messages so long chats stay small
- [ ] Next project: a document Q&A bot
 