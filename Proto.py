import pyttsx3
import speech_recognition as sr
import time
import threading
import wikipedia as wiki

class ProtoAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.wake_words = ["proto", "hey proto"]
        self.running = True
        self.mic = sr.Microphone()

    def speak(self, text):
        """Convert text to speech with visual feedback"""
        print(f"PROTO: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen_command(self, timeout=5):
        """Listen for a single command with better error handling"""
        with self.mic as source:
            print("\n[Listening for command...]")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            
            try:
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout,
                    phrase_time_limit=7  # Increased time limit
                )
                print("[Processing speech...]")
                return self.recognizer.recognize_google(audio).lower()
            except sr.WaitTimeoutError:
                print("[Timeout while listening]")
                return ""
            except sr.UnknownValueError:
                print("[Could not understand audio]")
                return ""
            except sr.RequestError as e:
                print(f"[API unavailable: {e}]")
                return ""
            except Exception as e:
                print(f"[Unexpected error: {e}]")
                return ""

    def process_command(self, command):
        """Handle recognized commands with exact matching"""
        command = command.lower().strip()
        print(f"User said: {command}")

        if not command:
            self.speak(f"I didn't hear that, please try again")
        elif "hello" in command or "hi" in command:
            self.speak(f"Hello, I am a prototype voice assistant made by Siddharth Sinha. This is a test model.")
        elif "how are you" in command:
            self.speak("I'm functioning perfectly, thank you!")
        elif "time" in command:
            self.speak(f"The time is {time.strftime('%I:%M %p')}")
        elif any(cmd in command for cmd in ["exit", "quit", "stop"]):
            self.speak(f"Goodbye!")
            self.running = False
        elif "describe yourself" in command:
            self.speak(f"I am a basic model using speech recognition model from python and using pttyx3, a prototype")
        else:
            self.speak("I didn't understand that command")

    def wake_word_detection(self):
        """Continuous wake word listening with improved reliability"""
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            print("Proto Assistant ready. Waiting for wake word...")
            
            while self.running:
                try:
                    print("\n[Listening for wake word...]")
                    audio = self.recognizer.listen(
                        source,   
                        timeout=3,
                        phrase_time_limit=5
                    )
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"Heard: {text}")

                    if any(wake_word in text.split() for wake_word in self.wake_words):
                        self.speak("Yes sir?")
                        command = self.listen_command()
                        if command:  # Only process if command was heard
                            self.process_command(command)
                            
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    continue
                except Exception as e:
                    print(f"Wake word error: {e}")
                    break

    def run(self):
        """Main execution method with proper resource cleanup"""
        try:
            listener_thread = threading.Thread(target=self.wake_word_detection)
            listener_thread.daemon = True
            listener_thread.start()

            while self.running:
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            self.running = False
            print("\nShutting down...")
        finally:
            if hasattr(self, 'mic'):
                self.mic.__exit__(None, None, None)  # Force release microphone

if __name__ == "__main__":
    assistant = ProtoAssistant()
    assistant.run()