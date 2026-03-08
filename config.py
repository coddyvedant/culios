"""
Configuration file for Voice Assistant
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).parent

# API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables")

# Model Configuration
STT_MODEL = os.getenv("STT_MODEL", "whisper-large-v3-turbo")
TTS_MODEL = os.getenv("TTS_MODEL", "canopylabs/orpheus-v1-english")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")

# Voice Configuration
VOICE = os.getenv("VOICE", "troy")  # Available: troy, alloy, echo, fable, onyx, nova, shimmer

# Wake Word Configuration
USE_WAKE_WORD = os.getenv("USE_WAKE_WORD", "false").lower() == "true"  # Set to true to require wake word
WAKE_WORD = os.getenv("WAKE_WORD", "hey nova").lower()
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Nova")

# Audio Configuration
SAMPLE_RATE = 16000  # 16kHz for Whisper
CHANNELS = 1  # Mono
CHUNK_SIZE = 1024
SILENCE_THRESHOLD = 0.020  # RMS threshold (0.0 to 1.0) - higher to ignore background noise
SILENCE_DURATION = 1.5  # Seconds of silence before stopping recording
MAX_RECORDING_TIME = 10  # Maximum recording time in seconds (reduced from 30)
MIN_RECORDING_TIME = 0.5  # Minimum recording time to avoid false triggers

# Paths
ASSETS_DIR = BASE_DIR / "assets"
SOUNDS_DIR = ASSETS_DIR / "sounds"
LOGS_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"

# Create directories if they don't exist
for directory in [ASSETS_DIR, SOUNDS_DIR, LOGS_DIR, TEMP_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Logging Configuration
LOG_FILE = LOGS_DIR / "assistant.log"
LOG_LEVEL = "INFO"

# Command Configuration
COMMAND_TIMEOUT = 10  # Seconds to wait for command execution

# Response Configuration
MAX_RESPONSE_LENGTH = 500  # Maximum characters for TTS response
