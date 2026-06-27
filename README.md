# AI Chatbot

A conversational AI chatbot built with Flask and the Google Gemini API, featuring multi-turn conversation memory and a responsive chat interface.

## Features

- Real-time conversational responses powered by Google Gemini (`gemini-2.5-flash`)
- Multi-turn conversation memory using session-based chat history, so the bot remembers earlier messages in the conversation
- Custom system prompt for natural, concise, and context-aware replies
- Honesty-aware prompting — the model is instructed to admit uncertainty instead of guessing
- Dynamic real-time date handling, since LLMs have a fixed training cutoff and no built-in clock
- Clean, responsive chat UI built with HTML, CSS, and JavaScript
- Clear Chat functionality to reset the conversation

## Tech Stack

- **Backend:** Python, Flask
- **AI Model:** Google Gemini API (`google-generativeai`)
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Environment:** XAMPP-free, run via Python directly

## How It Works

1. The user types a message in the chat interface.
2. JavaScript sends the message to the Flask backend via a POST request to `/chat`.
3. Flask rebuilds the conversation history and sends it, along with the new message and system prompt, to the Gemini API.
4. Gemini generates a response, which Flask returns as JSON.
5. The frontend displays the AI's reply in the chat window.

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Shrinidhi-111/AI-Chatbot.git
   cd AI-Chatbot
   ```

2. Install dependencies:
   ```bash
   pip install flask google-generativeai
   ```

3. Add your Gemini API key as an environment variable (get one free at [Google AI Studio](https://aistudio.google.com/apikey)):
   ```bash
   set GEMINI_API_KEY=your_api_key_here      # Windows
   export GEMINI_API_KEY=your_api_key_here   # macOS/Linux
   ```

4. Run the app:
   ```bash
   python app.py
   ```

5. Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

## Project Structure

```
AI-CHATBOT/
├── app.py              # Flask backend, Gemini API integration
├── templates/
│   └── index.html      # Chat UI (HTML, CSS, JS)
└── README.md
```

## Known Limitations

- The model can occasionally produce incorrect information (a known limitation of all LLMs, called hallucination); the system prompt mitigates this but doesn't eliminate it.
- Conversation history is stored in the Flask session and currently limited to the most recent messages to keep responses fast.
- No persistent database — chat history resets when the server restarts.




[GitHub](https://github.com/Shrinidhi-111)
