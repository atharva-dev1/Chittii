import pyttsx3
import datetime
import webbrowser
import os
import requests
import json
import time
import random
import sys
import subprocess
from threading import Thread


class JarvisAI:
    def __init__(self):
        print("=" * 50)
        print("Chithii AI Assistant - Initializing")
        print("=" * 50)

        # Initialize text-to-speech
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 180)
            self.engine.setProperty('volume', 0.9)
            print("✓ Speech engine initialized")
        except Exception as e:
            print(f"✗ Speech engine error: {e}")
            self.engine = None

        # Check for microphone
        self.has_microphone = self.check_microphone()

        # User configuration
        self.user_name = "Sir"
        self.mode = "text"  # Default to text mode

        # AI personality
        self.personality = {
            "greetings": [
                "Good to see you, sir.",
                "Systems online and ready.",
                "At your service.",
                "How may I assist you today?"
            ],
            "acknowledgments": [
                "Certainly",
                "Right away",
                "On it",
                "Processing",
                "Understood"
            ],
            "farewells": [
                "Goodbye, sir.",
                "Systems going idle.",
                "Until next time.",
                "Signing off."
            ]
        }

        print(f"\nJ.A.R.V.I.S. v1.0 Ready")
        print(f"User: {self.user_name}")
        print(f"Mode: {self.mode}")
        print("-" * 50)

        self.greet()

    def check_microphone(self):
        """Check if microphone is available"""
        try:
            import speech_recognition as sr
            print("✓ Speech recognition module available")
            return True
        except ImportError:
            print("✗ Speech recognition module not installed")
            return False
        except Exception as e:
            print(f"✗ Microphone check failed: {e}")
            return False

    def speak(self, text):
        """Convert text to speech"""
        if self.engine:
            print(f"🤖 J.A.R.V.I.S.: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        else:
            print(f"🤖 J.A.R.V.I.S. (Text Only): {text}")

    def listen_voice(self):
        """Listen for voice commands (if microphone available)"""
        if not self.has_microphone:
            self.speak("Microphone not available. Please switch to text mode.")
            return ""

        try:
            import speech_recognition as sr
            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("\n🎤 Listening... (Speak now)")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5, phrase_time_limit=5)

            command = r.recognize_google(audio)
            print(f"👤 You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            self.speak("I didn't catch that. Could you repeat?")
            return ""
        except sr.RequestError:
            self.speak("Speech service unavailable. Check your internet.")
            return ""
        except Exception as e:
            print(f"Listening error: {e}")
            return ""

    def listen_text(self):
        """Get text input from user"""
        try:
            command = input("\n👤 You: ").strip()
            return command.lower()
        except KeyboardInterrupt:
            return "exit"
        except Exception:
            return ""

    def greet(self):
        """Greet the user"""
        greeting = random.choice(self.personality["greetings"])
        self.speak(greeting)

        # Show help
        time.sleep(0.5)
        self.show_help()

    def show_help(self):
        """Display available commands"""
        print("\n" + "=" * 50)
        print("📋 AVAILABLE COMMANDS:")
        print("=" * 50)
        print("• 'time' - Current time")
        print("• 'date' - Today's date")
        print("• 'search [query]' - Web search")
        print("• 'open [site]' - Open website (google, youtube, github)")
        print("• 'joke' - Tell a joke")
        print("• 'news' - Latest headlines")
        print("• 'weather [city]' - Weather information")
        print("• 'system' - System information")
        print("• 'mode voice/text' - Switch input mode")
        print("• 'help' - Show this help")
        print("• 'exit' - Close Chithii.")
        print("=" * 50 + "\n")

    def process_command(self, command):
        """Process and execute commands"""
        if not command:
            return True

        cmd = command.lower()

        # Exit command
        if cmd in ["exit", "quit", "goodbye", "bye", "sleep"]:
            farewell = random.choice(self.personality["farewells"])
            self.speak(farewell)
            return False

        # Help command
        elif cmd == "help":
            self.show_help()
            return True

        # Mode switching
        elif "mode voice" in cmd:
            if self.has_microphone:
                self.mode = "voice"
                self.speak("Switched to voice mode. Say 'Chithii' to activate.")
            else:
                self.speak("Voice mode not available. Microphone required.")
            return True

        elif "mode text" in cmd:
            self.mode = "text"
            self.speak("Switched to text mode.")
            return True

        # Time
        elif "time" in cmd:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The time is {current_time}")
            return True

        # Date
        elif "date" in cmd:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today is {current_date}")
            return True

        # Open websites
        elif "open" in cmd:
            if "youtube" in cmd:
                self.speak("Opening YouTube")
                webbrowser.open("https://youtube.com")
            elif "google" in cmd:
                self.speak("Opening Google")
                webbrowser.open("https://google.com")
            elif "github" in cmd:
                self.speak("Opening GitHub")
                webbrowser.open("https://github.com")
            elif "chatgpt" in cmd or "gpt" in cmd:
                self.speak("Opening ChatGPT")
                webbrowser.open("https://chat.openai.com")
            else:
                self.speak("Which website should I open?")
            return True

        # Search web
        elif "search" in cmd:
            query = cmd.replace("search", "").strip()
            if query:
                self.speak(f"Searching for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                self.speak("What would you like me to search for?")
            return True

        # Jokes
        elif "joke" in cmd:
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything.",
                "Why did the computer go to the doctor? It had a virus!",
                "What do you call a fake noodle? An impasta.",
                "Why did the AI cross the road? To optimize the chicken's pathfinding algorithm.",
                "What's an AI's favorite type of music? Al-gorithms!"
            ]
            self.speak(random.choice(jokes))
            return True

        # System info
        elif "system" in cmd or "status" in cmd:
            import platform
            import psutil

            system = platform.system()
            processor = platform.processor()
            memory = psutil.virtual_memory()

            info = f"""
            System Information:
            OS: {system}
            Processor: {processor}
            Memory: {memory.percent}% used
            Available RAM: {memory.available // (1024 ** 3)} GB
            """
            print(info)
            self.speak("Displaying system information")
            return True

        # Weather (simplified - no API key needed)
        elif "weather" in cmd:
            city = cmd.replace("weather", "").strip()
            if city:
                self.speak(f"Checking weather for {city}")
                try:
                    webbrowser.open(f"https://www.google.com/search?q=weather+{city}")
                except:
                    self.speak("Weather service temporarily unavailable")
            else:
                self.speak("Which city's weather would you like to check?")
            return True

        # News
        elif "news" in cmd:
            self.speak("Fetching latest headlines")
            try:
                webbrowser.open("https://news.google.com")
            except:
                self.speak("News service unavailable")
            return True

        # Calculator
        elif "calculate" in cmd or "what is" in cmd:
            try:
                # Simple calculation
                expression = cmd.replace("calculate", "").replace("what is", "").strip()
                if expression:
                    # Very basic evaluation (for safety)
                    if "+" in expression:
                        nums = expression.split("+")
                        result = float(nums[0].strip()) + float(nums[1].strip())
                    elif "-" in expression:
                        nums = expression.split("-")
                        result = float(nums[0].strip()) - float(nums[1].strip())
                    elif "*" in expression or "x" in expression:
                        expr = expression.replace("x", "*")
                        nums = expr.split("*")
                        result = float(nums[0].strip()) * float(nums[1].strip())
                    elif "/" in expression:
                        nums = expression.split("/")
                        result = float(nums[0].strip()) / float(nums[1].strip())
                    else:
                        result = "I can't calculate that"

                    self.speak(f"The result is {result}")
            except:
                self.speak("I couldn't calculate that")
            return True

        # Default response
        else:
            responses = [
                "Interesting. Could you elaborate?",
                "I'm not sure I understand. Try 'help' for commands.",
                "Processing... That's an unusual request.",
                "Let me think about that...",
                "Could you rephrase that?"
            ]
            self.speak(random.choice(responses))
            return True

    def run(self):
        """Main run loop"""
        running = True

        while running:
            try:
                # Get command based on mode
                if self.mode == "voice":
                    self.speak("Say your command")
                    command = self.listen_voice()
                else:
                    command = self.listen_text()

                # Process command
                if command:
                    running = self.process_command(command)

            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user")
                self.speak("Emergency shutdown initiated")
                running = False
            except Exception as e:
                print(f"Error: {e}")
                self.speak("System error detected. Recovering...")
                time.sleep(1)


def install_requirements():
    """Helper function to install required packages"""
    print("\n🔧 Installing required packages...")

    requirements = [
        "pyttsx3",
        "requests",
        "psutil",
        "wikipedia",
        "pyautogui"
    ]

    for package in requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✓ Installed: {package}")
        except:
            print(f"✗ Failed to install: {package}")

    print("\n📝 Note: For voice mode, you'll need to install PyAudio separately.")
    print("Run these commands:")
    print("pip install pipwin")
    print("pipwin install pyaudio")
    print("\nOr download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")


if __name__ == "__main__":
    print("🤖 C H I T H I I...")
    print("=" * 50)

    # Ask if user wants to install requirements
    choice = input("Do you want to check/install requirements? (y/n): ").lower()

    if choice == 'y':
        install_requirements()

    # Start J.A.R.V.I.S.
    try:
        jarvis = JarvisAI()
        jarvis.run()
    except Exception as e:
        print(f"\n❌ Error starting J.A.R.V.I.S.: {e}")
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure you have Python 3.7+ installed")
        print("2. Try: pip install pyttsx3")
        print("3. For voice: pip install SpeechRecognition")
        print("4. Download PyAudio .whl file manually")
        input("\nPress Enter to exit...")