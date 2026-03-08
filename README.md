# 🎤 Nova - AI Voice Assistant

A powerful Python-based AI Voice Assistant similar to Alexa or Google Assistant, powered by Groq API for ultra-fast Speech-to-Text and Text-to-Speech capabilities.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

### 🎯 Core Functionality

- **Wake Word Detection** - Activate with "Hey Nova" or custom wake word
- **Speech Recognition** - Groq Whisper API for accurate transcription
- **Natural Voice Responses** - Groq Orpheus TTS for natural-sounding speech
- **AI-Powered Conversations** - Chat with AI using Groq's LLM models

### 🛠️ Command Capabilities

#### System Commands

- Open applications (Notepad, Calculator, Browser, etc.)
- Control system functions
- File and folder management

#### Web Commands

- Search Google
- Search YouTube
- Open websites
- Fetch information

#### Utility Commands

- Tell time and date
- Perform calculations
- Tell jokes
- Answer questions

#### AI Conversation

- Natural conversation mode
- Context-aware responses
- General knowledge queries

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Microphone and speakers
- Groq API key ([Get one here](https://console.groq.com/))

### Step 1: Clone or Download

```bash
cd voice_assistant
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On Linux/Mac
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

1. Copy `.env.example` to `.env`:

```bash
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

2. Edit `.env` and add your Groq API key:

```
GROQ_API_KEY=your_groq_api_key_here
WAKE_WORD=hey nova
ASSISTANT_NAME=Nova
```

## 📦 Project Structure

```
voice_assistant/
│
├── main.py                    # Main entry point
├── gui.py                     # Optional GUI interface
├── assistant.py               # Core assistant logic
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create this)
├── .env.example              # Example environment file
│
├── modules/                   # Core modules
│   ├── speech_to_text.py     # Speech recognition
│   ├── text_to_speech.py     # Voice synthesis
│   ├── wake_word.py          # Wake word detection
│   └── command_handler.py    # Command processing
│
├── utils/                     # Utility modules
│   ├── audio_utils.py        # Audio recording/playback
│   └── logger.py             # Logging configuration
│
├── assets/                    # Asset files
│   └── sounds/               # Sound effects
│
├── logs/                      # Log files
│   └── assistant.log         # Application logs
│
└── temp/                      # Temporary files
    └── *.wav                 # Temporary audio files
```

## 🎮 Usage

### Command Line Interface

```bash
python main.py
```

### Graphical User Interface

```bash
python gui.py
```

### Example Commands

Say the wake word followed by your command:

```
"Hey Nova, what time is it?"
"Hey Nova, search Python tutorials"
"Hey Nova, open YouTube"
"Hey Nova, tell me a joke"
"Hey Nova, calculate 25 times 4"
"Hey Nova, what's the weather like?"
```

## ⚙️ Configuration

Edit `config.py` or `.env` to customize:

- **Wake Word**: Change to your preferred activation phrase
- **Voice**: Choose different TTS voices (troy, alloy, echo, fable, etc.)
- **Models**: Switch between different Groq models
- **Audio Settings**: Adjust sample rate, silence detection, etc.

## 🔧 API Models Used

### Speech-to-Text

- **whisper-large-v3-turbo** - Fast and accurate (default)
- **whisper-large-v3** - Higher accuracy

### Text-to-Speech

- **canopylabs/orpheus-v1-english** - Natural English voice

### Language Model

- **llama-3.3-70b-versatile** - Fast conversational AI

## 📝 Command Categories

### Time & Date

```
"What time is it?"
"What's the date today?"
```

### System Control

```
"Open Notepad"
"Open Calculator"
"Open Chrome"
```

### Web Operations

```
"Search for Python tutorials"
"Open YouTube"
"Search YouTube for music videos"
"Open google.com"
```

### Utilities

```
"Calculate 15 plus 27"
"Tell me a joke"
"What's the weather?"
```

### AI Conversation

```
"Tell me about artificial intelligence"
"Explain quantum computing"
"What is machine learning?"
```

## 🐛 Troubleshooting

### Microphone Not Working

1. Check system microphone permissions
2. Test with: `python -c "from utils.audio_utils import test_microphone; test_microphone()"`
3. List devices: `python -c "from utils.audio_utils import get_audio_devices; get_audio_devices()"`

### API Errors

- Verify your Groq API key in `.env`
- Check API rate limits at [console.groq.com](https://console.groq.com/)
- Review logs in `logs/assistant.log`

### Audio Issues

- Update audio drivers
- Install PyAudio: `pip install pyaudio`
- On Linux: `sudo apt-get install portaudio19-dev python3-pyaudio`

### Wake Word Not Detected

- Speak clearly near the microphone
- Adjust `SILENCE_THRESHOLD` in `config.py`
- Try alternative wake words in `.env`

## 📊 Logging

Logs are automatically saved to `logs/assistant.log` with:

- Timestamps
- Command history
- API calls
- Errors and warnings

View logs in real-time:

```bash
tail -f logs/assistant.log  # Linux/Mac
Get-Content logs\assistant.log -Wait  # Windows PowerShell
```

## 🔒 Security

- ✅ API keys stored in `.env` (not in code)
- ✅ `.env` added to `.gitignore`
- ✅ No hardcoded credentials
- ⚠️ System commands limited for safety

## 🚧 Advanced Features

### Custom Commands

Add new commands in `modules/command_handler.py`:

```python
def _my_custom_command(self) -> str:
    # Your logic here
    return "Response text"
```

### Plugin System

Create plugins in `modules/plugins/` to extend functionality.

### Multi-Language Support

Change language in `.env`:

```
LANGUAGE=es  # Spanish
LANGUAGE=fr  # French
```

## 📈 Performance

- **Speech-to-Text**: ~1-2 seconds
- **Text-to-Speech**: ~1-2 seconds
- **AI Response**: ~1-3 seconds
- **Total Latency**: ~3-7 seconds per interaction

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [Groq](https://groq.com/) - For ultra-fast AI inference
- [OpenAI Whisper](https://openai.com/research/whisper) - Speech recognition model
- Orpheus - Text-to-speech engine

## 📞 Support

For issues and questions:

- Check `logs/assistant.log`
- Review [Groq Documentation](https://console.groq.com/docs)
- Open an issue on GitHub

## 🎯 Roadmap

- [ ] Multi-language support
- [ ] Custom voice training
- [ ] Smart home integration
- [ ] Mobile app
- [ ] Voice memory system
- [ ] Plugin marketplace
- [ ] Offline mode

---

**Made with ❤️ using Groq API**
