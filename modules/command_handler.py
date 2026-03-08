"""
Command handler for processing user commands
"""
import re
import os
import webbrowser
import subprocess
import platform
from datetime import datetime
from typing import Optional
import config
from groq import Groq
from utils.logger import get_logger

logger = get_logger(__name__)


class CommandHandler:
    """Handle various types of commands"""
    
    def __init__(self):
        self.client = Groq(api_key=config.GROQ_API_KEY)
        self.system = platform.system()
        logger.info(f"✓ Command handler initialized (OS: {self.system})")
        
        # Command patterns
        self.patterns = {
            'time': re.compile(r'\b(what|tell).*time\b', re.IGNORECASE),
            'date': re.compile(r'\b(what|tell).*date|what.*day\b', re.IGNORECASE),
            'open_app': re.compile(r'\b(open|launch|start)\s+(\w+)', re.IGNORECASE),
            'search': re.compile(r'\b(search|google|find)\s+(.*)', re.IGNORECASE),
            'youtube': re.compile(r'\b(youtube|play)\s+(.*)', re.IGNORECASE),
            'website': re.compile(r'\b(open|visit|go to)\s+(\w+\.com|\w+\.org)', re.IGNORECASE),
            'weather': re.compile(r'\bweather\b', re.IGNORECASE),
            'joke': re.compile(r'\b(joke|funny)\b', re.IGNORECASE),
            'calculate': re.compile(r'\b(calculate|compute|what is)\s+([0-9+\-*/^().\s]+)', re.IGNORECASE),
            'shutdown': re.compile(r'\b(shutdown|turn off|power off)\b', re.IGNORECASE),
            'restart': re.compile(r'\b(restart|reboot)\b', re.IGNORECASE),
        }
    
    def process_command(self, command: str) -> str:
        """
        Process user command and return response
        
        Args:
            command: User command text
            
        Returns:
            Response text
        """
        if not command:
            return "I didn't catch that. Could you repeat?"
        
        command = command.strip()
        logger.info(f"Processing command: '{command}'")
        
        # Check for specific command patterns
        for cmd_type, pattern in self.patterns.items():
            match = pattern.search(command)
            if match:
                return self._execute_command(cmd_type, match, command)
        
        # If no pattern matches, use AI for general conversation
        return self._ai_response(command)
    
    def _execute_command(self, cmd_type: str, match, command: str) -> str:
        """Execute specific command type"""
        try:
            if cmd_type == 'time':
                return self._get_time()
            
            elif cmd_type == 'date':
                return self._get_date()
            
            elif cmd_type == 'open_app':
                app_name = match.group(2)
                return self._open_application(app_name)
            
            elif cmd_type == 'search':
                query = match.group(2)
                return self._search_google(query)
            
            elif cmd_type == 'youtube':
                query = match.group(2)
                return self._search_youtube(query)
            
            elif cmd_type == 'website':
                url = match.group(2)
                return self._open_website(url)
            
            elif cmd_type == 'weather':
                return self._get_weather()
            
            elif cmd_type == 'joke':
                return self._tell_joke()
            
            elif cmd_type == 'calculate':
                expression = match.group(2)
                return self._calculate(expression)
            
            elif cmd_type == 'shutdown':
                return self._shutdown_system()
            
            elif cmd_type == 'restart':
                return self._restart_system()
            
        except Exception as e:
            logger.error(f"Error executing command: {e}")
            return f"Sorry, I encountered an error: {str(e)}"
        
        return "I'm not sure how to handle that command."
    
    def _get_time(self) -> str:
        """Get current time"""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"The current time is {time_str}"
    
    def _get_date(self) -> str:
        """Get current date"""
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}"
    
    def _open_application(self, app_name: str) -> str:
        """Open application"""
        try:
            app_name = app_name.lower()
            logger.info(f"Opening application: {app_name}")
            
            # Common applications mapping
            apps = {
                'notepad': 'notepad.exe',
                'calculator': 'calc.exe',
                'chrome': 'chrome.exe',
                'firefox': 'firefox.exe',
                'edge': 'msedge.exe',
                'explorer': 'explorer.exe',
                'word': 'winword.exe',
                'excel': 'excel.exe',
                'powerpoint': 'powerpnt.exe',
            }
            
            if app_name in apps:
                if self.system == "Windows":
                    subprocess.Popen(apps[app_name], shell=True)
                else:
                    subprocess.Popen([app_name])
                return f"Opening {app_name}"
            else:
                # Try to open directly
                subprocess.Popen([app_name], shell=True)
                return f"Trying to open {app_name}"
                
        except Exception as e:
            logger.error(f"Error opening application: {e}")
            return f"Sorry, I couldn't open {app_name}"
    
    def _search_google(self, query: str) -> str:
        """Search Google"""
        try:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Searching Google for {query}"
        except Exception as e:
            logger.error(f"Error searching Google: {e}")
            return "Sorry, I couldn't perform the search"
    
    def _search_youtube(self, query: str) -> str:
        """Search YouTube"""
        try:
            url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Searching YouTube for {query}"
        except Exception as e:
            logger.error(f"Error searching YouTube: {e}")
            return "Sorry, I couldn't search YouTube"
    
    def _open_website(self, url: str) -> str:
        """Open website"""
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            webbrowser.open(url)
            return f"Opening {url}"
        except Exception as e:
            logger.error(f"Error opening website: {e}")
            return f"Sorry, I couldn't open {url}"
    
    def _get_weather(self) -> str:
        """Get weather information"""
        # Using AI to provide weather info
        return self._ai_response("What's the weather like today? Provide a general response.")
    
    def _tell_joke(self) -> str:
        """Tell a joke"""
        response = self._ai_response("Tell me a short, funny joke")
        return response
    
    def _calculate(self, expression: str) -> str:
        """Calculate mathematical expression"""
        try:
            # Clean the expression
            expression = expression.strip()
            # Basic safety check
            allowed_chars = set('0123456789+-*/()^. ')
            if not all(c in allowed_chars for c in expression):
                return "Sorry, I can only calculate basic mathematical expressions"
            
            # Replace ^ with **
            expression = expression.replace('^', '**')
            
            # Evaluate
            result = eval(expression)
            return f"The result is {result}"
        except Exception as e:
            logger.error(f"Calculation error: {e}")
            return "Sorry, I couldn't calculate that"
    
    def _shutdown_system(self) -> str:
        """Shutdown system"""
        return "I cannot shutdown the system for safety reasons. Please do it manually."
    
    def _restart_system(self) -> str:
        """Restart system"""
        return "I cannot restart the system for safety reasons. Please do it manually."
    
    def _ai_response(self, command: str) -> str:
        """Get AI response for general conversation"""
        try:
            logger.info("Getting AI response...")
            
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": f"You are {config.ASSISTANT_NAME}, a helpful and friendly voice assistant. "
                                   "Provide concise, natural responses suitable for text-to-speech. "
                                   "Keep responses under 100 words. Be conversational and helpful."
                    },
                    {
                        "role": "user",
                        "content": command
                    }
                ],
                model=config.LLM_MODEL,
                temperature=0.7,
                max_tokens=200
            )
            
            response = chat_completion.choices[0].message.content
            logger.info(f"AI response: {response}")
            return response
            
        except Exception as e:
            logger.error(f"Error getting AI response: {e}")
            return "Sorry, I'm having trouble processing that request right now."
