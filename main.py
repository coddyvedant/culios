"""
Main entry point for Voice Assistant
"""
import sys
from assistant import VoiceAssistant
from utils.logger import get_logger
import config

logger = get_logger(__name__)


def print_banner():
    """Print application banner"""
    wake_status = "DISABLED - Just speak your command!" if not config.USE_WAKE_WORD else f'ENABLED - Say "{config.WAKE_WORD}" first'
    
    banner = f"""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        {config.ASSISTANT_NAME.upper()} - AI VOICE ASSISTANT                    ║
║                                                          ║
║  Powered by Groq API                                     ║
║  Speech-to-Text: Whisper                                 ║
║  Text-to-Speech: Orpheus                                 ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝

Wake Word: {wake_status}
Voice: {config.VOICE}
Models: {config.STT_MODEL} | {config.LLM_MODEL}

Commands:
  - {'Just speak your command naturally' if not config.USE_WAKE_WORD else 'Say the wake word followed by your command'}
  - Press Ctrl+C to exit

Examples:
  {'What time is it?' if not config.USE_WAKE_WORD else f'"{config.WAKE_WORD}, what time is it?"'}
  {'Search Python tutorials' if not config.USE_WAKE_WORD else f'"{config.WAKE_WORD}, search Python tutorials"'}
  {'Tell me a joke' if not config.USE_WAKE_WORD else f'"{config.WAKE_WORD}, tell me a joke"'}
  {'Open YouTube' if not config.USE_WAKE_WORD else f'"{config.WAKE_WORD}, open YouTube"'}

════════════════════════════════════════════════════════════
"""
    print(banner)


def main():
    """Main function"""
    try:
        # Print banner
        print_banner()
        
        # Create and start assistant
        assistant = VoiceAssistant()
        assistant.start()
    
    except KeyboardInterrupt:
        logger.info("\nShutting down...")
        sys.exit(0)
    
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
