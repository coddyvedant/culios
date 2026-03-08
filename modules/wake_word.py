"""
Wake word detection module
"""
import re
from typing import Optional
import config
from utils.logger import get_logger

logger = get_logger(__name__)


class WakeWordDetector:
    """Detect wake word in transcribed text"""
    
    def __init__(self, wake_word: str = None):
        self.wake_word = (wake_word or config.WAKE_WORD).lower()
        self.wake_patterns = self._create_patterns()
        logger.info(f"✓ Wake word detector initialized: '{self.wake_word}'")
    
    def _create_patterns(self) -> list:
        """Create regex patterns for wake word detection"""
        # Split wake word into parts
        words = self.wake_word.split()
        
        patterns = []
        
        # Exact match
        patterns.append(re.compile(r'\b' + re.escape(self.wake_word) + r'\b', re.IGNORECASE))
        
        # Flexible match (allowing small variations)
        if len(words) > 1:
            flexible = r'\b' + r'\s*'.join(re.escape(word) for word in words) + r'\b'
            patterns.append(re.compile(flexible, re.IGNORECASE))
        
        # Alternative spellings for common wake words (including misrecognitions)
        alternatives = {
            'hey nova': [
                'nova',           # Just "nova"
                'hey nora',       # Common misrecognition
                'a nova',         # Common misrecognition
                'ano va',         # Split recognition
                'hey noah',       # Very common misrecognition
                'hey noga',       # Common misrecognition
                'noah',           # Just "noah"
                'noga',           # Just "noga"
                'hey no va',      # Split version
                'de nova',        # Accent variation
                'de noga',        # Accent variation
            ],
            'hey assistant': ['assistant', 'hey assistance'],
            'ok google': ['google', 'okay google'],
            'alexa': ['alexia', 'alex'],
        }
        
        if self.wake_word in alternatives:
            for alt in alternatives[self.wake_word]:
                patterns.append(re.compile(r'\b' + re.escape(alt) + r'\b', re.IGNORECASE))
        
        return patterns
    
    def detect(self, text: str) -> tuple[bool, Optional[str]]:
        """
        Detect wake word in text
        
        Args:
            text: Transcribed text to check
            
        Returns:
            Tuple of (detected: bool, command: str or None)
        """
        if not text:
            return False, None
        
        text_lower = text.lower()
        
        # Check all patterns
        for pattern in self.wake_patterns:
            match = pattern.search(text_lower)
            if match:
                # Extract command after wake word
                command = text[match.end():].strip()
                logger.info(f"✓ Wake word detected! Command: '{command}'")
                return True, command if command else None
        
        return False, None
    
    def is_wake_word_only(self, text: str) -> bool:
        """Check if text contains only the wake word"""
        detected, command = self.detect(text)
        return detected and not command
    
    def extract_command(self, text: str) -> Optional[str]:
        """Extract command from text (after wake word)"""
        detected, command = self.detect(text)
        if detected:
            return command if command else text
        return text  # Return original if no wake word
