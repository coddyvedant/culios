# 🚀 Quick Start Guide

## Nova Voice Assistant is Ready!

### ✅ System Status

- ✓ All dependencies installed
- ✓ Groq API connected
- ✓ Speech-to-Text: Working (Whisper)
- ✓ Text-to-Speech: Offline mode (pyttsx3 fallback)
- ✓ Wake word detection: Ready
- ✓ Command handler: Operational

### 📝 Current Configuration

- **Wake Word**: "hey nova"
- **Assistant Name**: Nova
- **Speech Recognition**: Groq Whisper (ultra-fast)
- **Voice Output**: Offline TTS (pyttsx3)
- **AI Model**: Llama 3.3 70B

### 🎯 How to Use

#### 1. Start the Assistant (CLI Mode)

```bash
python main.py
```

The assistant will:

1. Show a welcome banner
2. Start listening for the wake word
3. Wait for your commands

#### 2. Speak Commands

Just say: **"Hey Nova, [your command]"**

Example commands:

- "Hey Nova, what time is it?"
- "Hey Nova, tell me a joke"
- "Hey Nova, search Python tutorials"
- "Hey Nova, open YouTube"
- "Hey Nova, calculate 25 times 4"

#### 3. Exit

Press `Ctrl+C` to stop the assistant.

---

## 🎨 Alternative: GUI Mode

For a graphical interface:

```bash
python gui.py
```

Features:

- Visual status indicators
- Real-time transcription display
- Click-to-talk button
- Command history
- Settings panel

---

## 📚 Supported Commands

### 🕒 Time & Date

- "What time is it?"
- "What's the date today?"
- "Tell me the current time"

### 🌐 Web Commands

- "Search [query]"
- "Google [query]"
- "YouTube [query]"
- "Open YouTube"
- "Open Google"

### 💻 System Commands

- "Open notepad"
- "Open calculator"
- "Open chrome"

### 🧮 Calculations

- "Calculate 5 plus 3"
- "What is 25 times 4"
- "Compute 100 divided by 5"

### 🤖 AI Conversation

- "Tell me a joke"
- "What is Python?"
- "Explain quantum physics"
- "How do I learn programming?"

---

## ⚙️ Optional: Enable Groq TTS

For better voice quality with Groq's TTS:

1. Visit: https://console.groq.com/playground?model=canopylabs%2Forpheus-v1-english
2. Accept the model terms
3. Restart the assistant

The system will automatically switch from offline TTS to Groq TTS.

---

## 🛠 Troubleshooting

### Microphone Not Working

Check your default microphone:

```bash
python -c "import sounddevice as sd; print(sd.query_devices())"
```

### Wake Word Not Detected

- Speak clearly
- Adjust volume
- Check microphone permissions
- Try alternative wake words: "nova", "hey assistant"

### No Sound Output

- Check system volume
- Verify speakers/headphones
- Try: `python test_system.py`

---

## 📁 Project Structure

```
voice_assistant/
├── main.py              # CLI interface ⭐ Start here
├── gui.py               # GUI interface
├── assistant.py         # Core logic
├── config.py            # Settings
├── test_system.py       # System tests
│
├── modules/
│   ├── speech_to_text.py   # Groq Whisper STT
│   ├── text_to_speech.py   # TTS with fallback
│   ├── wake_word.py         # Wake word detection
│   └── command_handler.py   # Command execution
│
├── utils/
│   ├── audio_utils.py       # Audio I/O
│   └── logger.py            # Logging system
│
└── assets/
    └── sounds/              # Audio assets
```

---

## 🔒 Security Note

Your API key is stored in `.env` file and never exposed in code.

---

## 🎉 You're All Set!

Start the assistant:

```bash
python main.py
```

Then say: **"Hey Nova, what can you do?"**

Enjoy your AI voice assistant! 🎤🤖
