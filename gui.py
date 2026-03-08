"""
Simple GUI for Voice Assistant using Tkinter
"""
import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
from assistant import VoiceAssistant
import config
from utils.logger import get_logger

logger = get_logger(__name__)


class VoiceAssistantGUI:
    """Simple GUI for Voice Assistant"""
    
    def __init__(self):
        self.window = tk.Tk()
        self.window.title(f"{config.ASSISTANT_NAME} Voice Assistant")
        self.window.geometry("700x600")
        self.window.configure(bg='#1e1e1e')
        
        # Assistant instance
        self.assistant = None
        self.is_running = False
        
        # Setup UI
        self._setup_ui()
        
    def _setup_ui(self):
        """Setup UI components"""
        # Title
        title_frame = tk.Frame(self.window, bg='#1e1e1e')
        title_frame.pack(pady=20)
        
        title = tk.Label(
            title_frame,
            text=f"{config.ASSISTANT_NAME} Voice Assistant",
            font=('Arial', 24, 'bold'),
            bg='#1e1e1e',
            fg='#00d4ff'
        )
        title.pack()
        
        subtitle = tk.Label(
            title_frame,
            text="Powered by Groq API",
            font=('Arial', 10),
            bg='#1e1e1e',
            fg='#888888'
        )
        subtitle.pack()
        
        # Status Frame
        status_frame = tk.Frame(self.window, bg='#2d2d2d', relief=tk.RAISED, borderwidth=2)
        status_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="● Offline",
            font=('Arial', 12, 'bold'),
            bg='#2d2d2d',
            fg='#ff4444'
        )
        self.status_label.pack(pady=10)
        
        # Info Frame
        info_frame = tk.Frame(self.window, bg='#2d2d2d')
        info_frame.pack(pady=5, padx=20, fill=tk.X)
        
        tk.Label(
            info_frame,
            text=f"Wake Word: \"{config.WAKE_WORD}\"",
            font=('Arial', 10),
            bg='#2d2d2d',
            fg='#cccccc'
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Label(
            info_frame,
            text=f"Voice: {config.VOICE}",
            font=('Arial', 10),
            bg='#2d2d2d',
            fg='#cccccc'
        ).pack(side=tk.RIGHT, padx=10)
        
        # Control Buttons
        button_frame = tk.Frame(self.window, bg='#1e1e1e')
        button_frame.pack(pady=20)
        
        self.start_button = tk.Button(
            button_frame,
            text="▶ Start Listening",
            command=self._start_assistant,
            font=('Arial', 12, 'bold'),
            bg='#00d4ff',
            fg='#000000',
            width=15,
            height=2,
            relief=tk.RAISED,
            borderwidth=3
        )
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(
            button_frame,
            text="■ Stop",
            command=self._stop_assistant,
            font=('Arial', 12, 'bold'),
            bg='#ff4444',
            fg='#ffffff',
            width=15,
            height=2,
            state=tk.DISABLED,
            relief=tk.RAISED,
            borderwidth=3
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        # Text Input Frame
        input_frame = tk.Frame(self.window, bg='#1e1e1e')
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(
            input_frame,
            text="Type Command:",
            font=('Arial', 10),
            bg='#1e1e1e',
            fg='#cccccc'
        ).pack(anchor=tk.W)
        
        text_entry_frame = tk.Frame(input_frame, bg='#1e1e1e')
        text_entry_frame.pack(fill=tk.X, pady=5)
        
        self.text_input = tk.Entry(
            text_entry_frame,
            font=('Arial', 12),
            bg='#2d2d2d',
            fg='#ffffff',
            insertbackground='#ffffff'
        )
        self.text_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.text_input.bind('<Return>', lambda e: self._send_text_command())
        
        self.send_button = tk.Button(
            text_entry_frame,
            text="Send",
            command=self._send_text_command,
            font=('Arial', 10, 'bold'),
            bg='#00d4ff',
            fg='#000000',
            width=8
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Log/Output Frame
        log_frame = tk.Frame(self.window, bg='#1e1e1e')
        log_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(
            log_frame,
            text="Activity Log:",
            font=('Arial', 10),
            bg='#1e1e1e',
            fg='#cccccc'
        ).pack(anchor=tk.W)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=('Consolas', 9),
            bg='#0d1117',
            fg='#00ff00',
            wrap=tk.WORD,
            height=15
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Initial log message
        self._log("Welcome! Click 'Start Listening' to begin.")
        self._log(f"Wake word: '{config.WAKE_WORD}'")
    
    def _log(self, message: str):
        """Add message to log"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
    
    def _start_assistant(self):
        """Start the voice assistant"""
        if not self.is_running:
            self.is_running = True
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.status_label.config(text="● Listening", fg='#00ff00')
            
            self._log("\n--- Starting Voice Assistant ---")
            
            # Start assistant in separate thread
            def run_assistant():
                try:
                    self.assistant = VoiceAssistant()
                    self.assistant.start()
                except Exception as e:
                    self._log(f"Error: {e}")
                    self._stop_assistant()
            
            thread = threading.Thread(target=run_assistant, daemon=True)
            thread.start()
    
    def _stop_assistant(self):
        """Stop the voice assistant"""
        if self.is_running:
            self.is_running = False
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_label.config(text="● Offline", fg='#ff4444')
            
            self._log("\n--- Voice Assistant Stopped ---")
            
            if self.assistant:
                self.assistant.stop()
    
    def _send_text_command(self):
        """Send text command"""
        command = self.text_input.get().strip()
        if not command:
            return
        
        self._log(f"\n> You: {command}")
        self.text_input.delete(0, tk.END)
        
        if not self.assistant:
            self.assistant = VoiceAssistant()
        
        # Process command in separate thread
        def process_cmd():
            try:
                response = self.assistant.process_text_command(command)
                self._log(f"< {config.ASSISTANT_NAME}: {response}")
            except Exception as e:
                self._log(f"Error: {e}")
        
        thread = threading.Thread(target=process_cmd, daemon=True)
        thread.start()
    
    def run(self):
        """Run the GUI"""
        self.window.protocol("WM_DELETE_WINDOW", self._on_closing)
        self.window.mainloop()
    
    def _on_closing(self):
        """Handle window closing"""
        if self.is_running:
            self._stop_assistant()
        self.window.destroy()


def main():
    """Main function"""
    app = VoiceAssistantGUI()
    app.run()


if __name__ == "__main__":
    main()
