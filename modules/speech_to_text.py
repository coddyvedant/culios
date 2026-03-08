"""
Speech-to-Text module using Groq Whisper API
"""
from groq import Groq
from pathlib import Path
import config
from utils.logger import get_logger

logger = get_logger(__name__)


class SpeechToText:
    """Convert speech to text using Groq Whisper API"""
    
    def __init__(self):
        self.client = Groq(api_key=config.GROQ_API_KEY)
        self.model = config.STT_MODEL
        logger.info(f"✓ Speech-to-Text initialized with model: {self.model}")
    
    def transcribe(self, audio_file: Path, language: str = "en") -> str:
        """
        Transcribe audio file to text
        
        Args:
            audio_file: Path to audio file
            language: Language code (e.g., 'en', 'es', 'fr')
            
        Returns:
            Transcribed text
        """
        try:
            logger.info(f"Transcribing audio: {audio_file.name}")
            
            with open(audio_file, "rb") as file:
                transcription = self.client.audio.transcriptions.create(
                    file=(audio_file.name, file.read()),
                    model=self.model,
                    language=language,
                    response_format="json",
                    temperature=0.0
                )
            
            text = transcription.text.strip()
            logger.info(f"✓ Transcription: '{text}'")
            return text
            
        except Exception as e:
            logger.error(f"✗ Transcription error: {e}")
            return ""
    
    def transcribe_with_timestamps(self, audio_file: Path, language: str = "en") -> dict:
        """
        Transcribe with word-level timestamps
        
        Args:
            audio_file: Path to audio file
            language: Language code
            
        Returns:
            Dictionary with text and timestamps
        """
        try:
            logger.info(f"Transcribing with timestamps: {audio_file.name}")
            
            with open(audio_file, "rb") as file:
                transcription = self.client.audio.transcriptions.create(
                    file=(audio_file.name, file.read()),
                    model=self.model,
                    language=language,
                    response_format="verbose_json",
                    timestamp_granularities=["word", "segment"],
                    temperature=0.0
                )
            
            return {
                "text": transcription.text,
                "words": transcription.words if hasattr(transcription, 'words') else [],
                "segments": transcription.segments if hasattr(transcription, 'segments') else []
            }
            
        except Exception as e:
            logger.error(f"✗ Transcription with timestamps error: {e}")
            return {"text": "", "words": [], "segments": []}
