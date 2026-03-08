"""
Text-to-Speech module using Groq Orpheus API with fallback to pyttsx3
"""
from groq import Groq
from pathlib import Path
import config
from utils.logger import get_logger
from utils.audio_utils import AudioPlayer
import pyttsx3

logger = get_logger(__name__)


class TextToSpeech:
    """Convert text to speech using Groq Orpheus API with offline fallback"""
    
    def __init__(self):
        self.client = Groq(api_key=config.GROQ_API_KEY)
        self.model = config.TTS_MODEL
        self.voice = config.VOICE
        self.player = AudioPlayer()
        self.use_fallback = False
        
        # Initialize fallback TTS engine
        try:
            self.fallback_engine = pyttsx3.init()
            self.fallback_engine.setProperty('rate', 175)  # Speed
            self.fallback_engine.setProperty('volume', 0.9)  # Volume
            logger.info(f"✓ Text-to-Speech initialized with model: {self.model}, voice: {self.voice}")
            logger.info("✓ Offline TTS fallback ready")
        except Exception as e:
            logger.warning(f"Could not initialize fallback TTS: {e}")
            self.fallback_engine = None
    
    def synthesize(self, text: str, save_path: Path = None, play_audio: bool = True) -> bytes:
        """
        Synthesize speech from text
        
        Args:
            text: Text to convert to speech
            save_path: Optional path to save audio file
            play_audio: Whether to play audio immediately
            
        Returns:
            Audio bytes
        """
        # Truncate text if too long
        if len(text) > config.MAX_RESPONSE_LENGTH:
            text = text[:config.MAX_RESPONSE_LENGTH] + "..."
            logger.warning(f"Text truncated to {config.MAX_RESPONSE_LENGTH} characters")
        
        # Try Groq TTS first (unless fallback is forced)
        if not self.use_fallback:
            try:
                logger.info(f"🔊 Synthesizing: '{text[:50]}...'")
                
                # Add vocal direction for more natural speech
                enhanced_text = f"[friendly] {text}"
                
                response = self.client.audio.speech.create(
                    model=self.model,
                    voice=self.voice,
                    input=enhanced_text,
                    response_format="wav"
                )
                
                # Get audio bytes (response is BinaryAPIResponse)
                audio_bytes = response.read()
                
                # Save to file if path provided
                if save_path:
                    with open(save_path, 'wb') as f:
                        f.write(audio_bytes)
                    logger.info(f"✓ Audio saved to: {save_path}")
                
                # Play audio
                if play_audio:
                    if save_path:
                        self.player.play_audio(save_path)
                    else:
                        # Save to temp and play
                        temp_path = config.TEMP_DIR / "temp_speech.wav"
                        with open(temp_path, 'wb') as f:
                            f.write(audio_bytes)
                        self.player.play_audio(temp_path)
                
                logger.info("✓ Speech synthesis completed")
                return audio_bytes
                
            except Exception as e:
                error_str = str(e)
                if "model_terms_required" in error_str:
                    logger.warning("⚠ Groq TTS requires terms acceptance. Using offline TTS.")
                    logger.warning("To use Groq TTS, accept terms at: https://console.groq.com/playground")
                    self.use_fallback = True
                else:
                    logger.error(f"✗ Groq TTS error: {e}")
                    logger.info("Switching to offline TTS")
                    self.use_fallback = True
        
        # Use fallback TTS (pyttsx3)
        if self.fallback_engine:
            try:
                logger.info(f"🔊 Speaking (offline): '{text[:50]}...'")
                self.fallback_engine.say(text)
                self.fallback_engine.runAndWait()
                logger.info("✓ Offline speech completed")
                return b""
            except Exception as e:
                logger.error(f"✗ Offline TTS error: {e}")
                return b""
        else:
            logger.error("✗ No TTS engine available")
            print(f"\n[ASSISTANT]: {text}\n")  # Fallback to text output
            return b""
    
    def speak(self, text: str):
        """Simple speak method"""
        self.synthesize(text, play_audio=True)
    
    def set_voice(self, voice: str):
        """Change voice"""
        self.voice = voice
        logger.info(f"Voice changed to: {voice}")
