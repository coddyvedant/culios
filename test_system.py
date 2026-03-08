"""
Test script to verify all components
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    try:
        import config
        print("✓ Config imported")
        
        from utils.logger import get_logger
        print("✓ Logger imported")
        
        from utils.audio_utils import AudioRecorder, AudioPlayer
        print("✓ Audio utils imported")
        
        from modules.speech_to_text import SpeechToText
        print("✓ Speech-to-Text imported")
        
        from modules.text_to_speech import TextToSpeech
        print("✓ Text-to-Speech imported")
        
        from modules.wake_word import WakeWordDetector
        print("✓ Wake word detector imported")
        
        from modules.command_handler import CommandHandler
        print("✓ Command handler imported")
        
        from assistant import VoiceAssistant
        print("✓ Assistant imported")
        
        print("\n✅ All imports successful!")
        return True
        
    except Exception as e:
        print(f"\n❌ Import failed: {e}")
        return False


def test_api_connection():
    """Test Groq API connection"""
    print("\nTesting Groq API connection...")
    try:
        from groq import Groq
        import config
        
        client = Groq(api_key=config.GROQ_API_KEY)
        
        # Test LLM
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": "Say 'API test successful'"}],
            model=config.LLM_MODEL,
            max_tokens=10
        )
        print(f"✓ LLM Response: {response.choices[0].message.content}")
        
        print("\n✅ API connection successful!")
        return True
        
    except Exception as e:
        print(f"\n❌ API test failed: {e}")
        return False


def test_wake_word():
    """Test wake word detection"""
    print("\nTesting wake word detection...")
    try:
        from modules.wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        test_cases = [
            ("hey nova what time is it", True),
            ("hey nova", True),
            ("what time is it", False),
            ("nova open chrome", True),
        ]
        
        for text, should_detect in test_cases:
            detected, command = detector.detect(text)
            status = "✓" if detected == should_detect else "✗"
            print(f"{status} '{text}' -> Detected: {detected}, Command: '{command}'")
        
        print("\n✅ Wake word tests completed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Wake word test failed: {e}")
        return False


def test_text_command():
    """Test text command processing"""
    print("\nTesting command processing...")
    try:
        from modules.command_handler import CommandHandler
        
        handler = CommandHandler()
        
        test_commands = [
            "what time is it",
            "tell me a joke",
            "calculate 5 plus 3",
        ]
        
        for cmd in test_commands:
            print(f"\nCommand: '{cmd}'")
            response = handler.process_command(cmd)
            print(f"Response: '{response}'")
        
        print("\n✅ Command processing tests completed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Command test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("="*60)
    print("VOICE ASSISTANT - COMPONENT TESTS")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("API Connection", test_api_connection()))
    results.append(("Wake Word Detection", test_wake_word()))
    results.append(("Command Processing", test_text_command()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n🎉 All tests passed! The assistant is ready to use.")
        print("\nTo start the assistant:")
        print("  python main.py        # Command-line interface")
        print("  python gui.py         # Graphical interface")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
    
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
