"""
Audio utilities for recording and processing audio
"""
import sounddevice as sd
import numpy as np
import wave
import time
from pathlib import Path
from typing import Optional, Tuple
import config
from utils.logger import get_logger

logger = get_logger(__name__)


class AudioRecorder:
    """Record audio from microphone"""
    
    def __init__(self):
        self.sample_rate = config.SAMPLE_RATE
        self.channels = config.CHANNELS
        self.is_recording = False
        self.frames = []
    
    def record_audio(self, duration: Optional[float] = None, 
                    silence_detection: bool = True) -> np.ndarray:
        """
        Record audio from microphone
        
        Args:
            duration: Fixed duration in seconds (None for silence detection)
            silence_detection: Enable automatic silence detection
            
        Returns:
            numpy array of audio data
        """
        logger.info("🎤 Recording started...")
        self.frames = []
        self.is_recording = True
        
        if duration:
            # Fixed duration recording
            recording = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype='int16'
            )
            sd.wait()
            self.is_recording = False
            logger.info("✓ Recording completed")
            return recording
        
        # Silence detection recording
        if silence_detection:
            return self._record_with_silence_detection()
        
        return np.array([])
    
    def _record_with_silence_detection(self) -> np.ndarray:
        """Record until silence is detected"""
        silence_start = None
        all_frames = []
        start_time = time.time()
        has_speech = False  # Track if we've detected any speech
        
        def callback(indata, frames, time_info, status):
            """Callback for audio stream"""
            if status:
                logger.warning(f"Audio status: {status}")
            
            all_frames.append(indata.copy())
            
            # Calculate RMS volume (normalized to 0-1 range)
            rms = np.sqrt(np.mean(indata.astype(np.float32)**2)) / 32768.0
            
            nonlocal silence_start, has_speech
            
            # Detect speech vs silence
            if rms > config.SILENCE_THRESHOLD:
                has_speech = True  # We've detected speech
                silence_start = None  # Reset silence timer
            else:
                # Only start silence timer if we've already detected speech
                if has_speech and silence_start is None:
                    silence_start = time.time()
        
        # Start recording stream
        with sd.InputStream(
            callback=callback,
            channels=self.channels,
            samplerate=self.sample_rate,
            dtype='int16',
            blocksize=config.CHUNK_SIZE
        ):
            while self.is_recording:
                # Check for silence duration (only after speech detected)
                if has_speech and silence_start:
                    silence_duration = time.time() - silence_start
                    if silence_duration > config.SILENCE_DURATION:
                        elapsed = time.time() - start_time
                        # Only stop if we've recorded long enough
                        if elapsed >= config.MIN_RECORDING_TIME:
                            logger.info(f"✓ Silence detected after {silence_duration:.1f}s")
                            break
                
                # Check max recording time
                if time.time() - start_time > config.MAX_RECORDING_TIME:
                    logger.info("Max recording time reached")
                    break
                
                sd.sleep(100)  # Check every 100ms
        
        self.is_recording = False
        
        if all_frames:
            recording = np.concatenate(all_frames, axis=0)
            duration = len(recording) / self.sample_rate
            logger.info(f"✓ Recording completed ({duration:.1f}s)")
            return recording
        
        return np.array([])
    
    def stop_recording(self):
        """Stop ongoing recording"""
        self.is_recording = False
    
    def save_audio(self, audio_data: np.ndarray, filepath: Path):
        """Save audio data to WAV file"""
        try:
            with wave.open(str(filepath), 'wb') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(2)  # 16-bit
                wf.setframerate(self.sample_rate)
                wf.writeframes(audio_data.tobytes())
            logger.info(f"Audio saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving audio: {e}")
            raise


class AudioPlayer:
    """Play audio files"""
    
    @staticmethod
    def play_audio(filepath: Path):
        """Play audio file"""
        try:
            # Read the audio file
            with wave.open(str(filepath), 'rb') as wf:
                sample_rate = wf.getframerate()
                channels = wf.getnchannels()
                audio_data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                
                # Reshape for multiple channels
                if channels > 1:
                    audio_data = audio_data.reshape(-1, channels)
            
            # Play the audio
            sd.play(audio_data, sample_rate)
            sd.wait()
            logger.info(f"✓ Played audio: {filepath.name}")
            
        except Exception as e:
            logger.error(f"Error playing audio: {e}")
            raise
    
    @staticmethod
    def play_bytes(audio_bytes: bytes, sample_rate: int = 24000):
        """Play audio from bytes"""
        try:
            # Convert bytes to numpy array
            audio_data = np.frombuffer(audio_bytes, dtype=np.int16)
            
            # Play the audio
            sd.play(audio_data, sample_rate)
            sd.wait()
            
        except Exception as e:
            logger.error(f"Error playing audio bytes: {e}")
            raise


def get_audio_devices():
    """List available audio devices"""
    devices = sd.query_devices()
    logger.info("Available audio devices:")
    for i, device in enumerate(devices):
        logger.info(f"  {i}: {device['name']}")
    return devices


def test_microphone() -> bool:
    """Test if microphone is working"""
    try:
        logger.info("Testing microphone...")
        recorder = AudioRecorder()
        audio = recorder.record_audio(duration=2.0, silence_detection=False)
        
        if len(audio) > 0:
            volume = np.abs(audio).mean()
            logger.info(f"✓ Microphone test successful (volume: {volume:.2f})")
            return True
        else:
            logger.error("✗ Microphone test failed: No audio captured")
            return False
            
    except Exception as e:
        logger.error(f"✗ Microphone test failed: {e}")
        return False
