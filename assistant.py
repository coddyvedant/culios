"""
Main Voice Assistant Logic
"""
import time
from pathlib import Path
import config
from utils.logger import get_logger
from utils.audio_utils import AudioRecorder, test_microphone
from modules.speech_to_text import SpeechToText
from modules.text_to_speech import TextToSpeech
from modules.wake_word import WakeWordDetector
from modules.command_handler import CommandHandler

logger = get_logger(__name__)


class VoiceAssistant:
    """Main Voice Assistant class"""
    
    def __init__(self):
        """Initialize the voice assistant"""
        logger.info("=" * 60)
        logger.info(f"Initializing {config.ASSISTANT_NAME} Voice Assistant")
        logger.info("=" * 60)
        
        # Initialize components
        self.recorder = AudioRecorder()
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.wake_word_detector = WakeWordDetector()
        self.command_handler = CommandHandler()
        
        # State
        self.is_running = False
        self.is_listening = False
        self.temp_audio_file = config.TEMP_DIR / "temp_recording.wav"
        
        logger.info(f"✓ {config.ASSISTANT_NAME} initialized successfully")
    
    def start(self):
        """Start the voice assistant"""
        logger.info(f"🚀 Starting {config.ASSISTANT_NAME}...")
        
        # Test microphone
        if not test_microphone():
            logger.error("Microphone test failed. Please check your microphone.")
            return
        
        # Welcome message
        self.tts.speak(f"Hello! I'm {config.ASSISTANT_NAME}, your voice assistant. I'm ready to help you!")
        
        self.is_running = True
        logger.info(f"✓ {config.ASSISTANT_NAME} is running")
        logger.info("=" * 60)
        if config.USE_WAKE_WORD:
            logger.info(f"🎤 SAY: '{config.WAKE_WORD.upper()}' + YOUR COMMAND")
            logger.info(f"📌 Example: '{config.WAKE_WORD}, what time is it?'")
            logger.info("Listening for wake word...")
        else:
            logger.info("🎤 JUST SPEAK YOUR COMMAND (No wake word required)")
            logger.info("📌 Example: 'What time is it?', 'Tell me a joke'")
            logger.info("Listening for commands...")
        logger.info("=" * 60)
        print(f"\n💡 TIP: Just speak naturally - wake word is {'ENABLED' if config.USE_WAKE_WORD else 'DISABLED'}\n")
        
        try:
            # Main loop
            while self.is_running:
                self._listen_for_wake_word()
        
        except KeyboardInterrupt:
            logger.info("\n⚠ Interrupted by user")
            self.stop()
        
        except Exception as e:
            logger.error(f"✗ Error in main loop: {e}")
            self.stop()
    
    def _listen_for_wake_word(self):
        """Listen for wake word"""
        try:
            # Record audio
            logger.info("🎤 Listening...")
            audio_data = self.recorder.record_audio(
                duration=None,
                silence_detection=True
            )
            
            if len(audio_data) == 0:
                return
            
            # Save audio
            self.recorder.save_audio(audio_data, self.temp_audio_file)
            
            # Transcribe
            text = self.stt.transcribe(self.temp_audio_file)
            
            if not text:
                return
            
            # Check for wake word (if enabled)
            if config.USE_WAKE_WORD:
                detected, command = self.wake_word_detector.detect(text)
                
                if detected:
                    logger.info("✓ Wake word detected!")
                    self._handle_command(command or text)
                else:
                    # Log when wake word is not detected (visible to user)
                    if len(text) > 10:  # Only log substantial text
                        logger.info(f"❌ No wake word in: '{text[:50]}...' (say '{config.WAKE_WORD}' first)")
                    # Ignore short/noise transcriptions
                    else:
                        logger.debug(f"Ignoring: '{text}'")
            else:
                # No wake word required - process all commands directly
                logger.info(f"📝 Command: '{text}'")
                self._handle_command(text)
        
        except Exception as e:
            logger.error(f"Error in wake word listener: {e}")
    
    def _handle_command(self, command: str):
        """Handle detected command"""
        try:
            # If command is empty or just wake word, prompt for command
            if not command or command.lower() in ['', config.WAKE_WORD]:
                self.tts.speak("Yes? How can I help you?")
                
                # Listen for actual command
                logger.info("🎤 Listening for command...")
                audio_data = self.recorder.record_audio(
                    duration=None,
                    silence_detection=True
                )
                
                if len(audio_data) > 0:
                    self.recorder.save_audio(audio_data, self.temp_audio_file)
                    command = self.stt.transcribe(self.temp_audio_file)
                else:
                    self.tts.speak("I didn't hear anything.")
                    return
            
            if not command:
                return
            
            logger.info(f"📝 Command: '{command}'")
            
            # Process command
            response = self.command_handler.process_command(command)
            
            # Speak response
            logger.info(f"💬 Response: '{response}'")
            self.tts.speak(response)
        
        except Exception as e:
            logger.error(f"Error handling command: {e}")
            self.tts.speak("Sorry, I encountered an error processing your request.")
    
    def stop(self):
        """Stop the voice assistant"""
        logger.info(f"Stopping {config.ASSISTANT_NAME}...")
        self.is_running = False
        
        # Goodbye message
        try:
            self.tts.speak(f"Goodbye! {config.ASSISTANT_NAME} is shutting down.")
        except:
            pass
        
        logger.info(f"✓ {config.ASSISTANT_NAME} stopped")
    
    def process_text_command(self, command: str) -> str:
        """Process text command (for testing or GUI)"""
        return self.command_handler.process_command(command)
