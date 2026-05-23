import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import subprocess
import wikipedia
import pyjokes
import ollama  # AI Chatbot
import pyautogui
import pywhatkit  # WhatsApp & YouTube
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class VoiceAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 175)
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
        self.chatbot_memory = []  # Stores AI chatbot conversations

    def speak(self, text):
        """Convert text to speech"""
        print(text)
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        """Listen to user voice input"""
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = self.recognizer.listen(source)
            try:
                print("Recognizing...")
                query = self.recognizer.recognize_google(audio).lower()
                print(f"You said: {query}")
                return query
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't catch that.")
                return ""
            except sr.RequestError:
                self.speak("Sorry, my speech service is down.")
                return ""

    def open_website(self, website):
        """Open a website"""
        webbrowser.open(f"https://www.{website}.com")
        self.speak(f"Opening {website}")

    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        self.speak(f"The time is {current_time}")

    def get_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        self.speak(f"Today's date is {current_date}")

    def search_wikipedia(self, query):
        """Search Wikipedia"""
        try:
            results = wikipedia.summary(query, sentences=2)
            self.speak(f"According to Wikipedia: {results}")
        except wikipedia.exceptions.DisambiguationError:
            self.speak("Your query refers to multiple topics. Can you be more specific?")
        except wikipedia.exceptions.PageError:
            self.speak("Sorry, I couldn't find any information on that.")

    def tell_joke(self):
        """Tell a joke"""
        joke = pyjokes.get_joke()
        self.speak(joke)

    def launch_app(self, app_name):
        """Launch applications"""
        try:
            if "chrome" in app_name:
                os.system("start chrome")
            elif "notepad" in app_name:
                os.system("notepad")
            elif "calculator" in app_name:
                os.system("calc")
            elif "whatsapp" in app_name:
                whatsapp_path = "C:\\Users\\YOUR_USERNAME\\AppData\\Local\\WhatsApp\\WhatsApp.exe"
                if os.path.exists(whatsapp_path):
                    os.startfile(whatsapp_path)
                else:
                    self.speak("WhatsApp is not installed or not found.")
            else:
                self.speak(f"Sorry, I don't know how to open {app_name}")
        except Exception as e:
            self.speak(f"Could not launch {app_name}. Error: {e}")

    def play_youtube(self, query):
        """Play a specific video on YouTube"""
        self.speak(f"Playing {query} on YouTube")
        pywhatkit.playonyt(query)

    def send_whatsapp_message(self, number, message):
        """Send a WhatsApp message"""
        try:
            formatted_number = f"+{number.strip()}"
            self.speak(f"Sending message to {formatted_number}")
            pywhatkit.sendwhatmsg_instantly(formatted_number, message)
            self.speak("Message sent successfully!")
        except Exception as e:
            self.speak(f"Failed to send message. Error: {e}")

    def search_google(self, query):
        """Google Search using Selenium"""
        self.speak(f"Searching Google for {query}")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.get(f"https://www.google.com/search?q={query}")

    def type_text(self):
        """Type text using voice"""
        self.speak("What should I type?")
        text = self.listen()
        pyautogui.write(text)

    def handle_unknown_query(self, query):
        """Handle AI-based conversations using chatbot"""
        self.chatbot_memory.append({"role": "user", "content": query})
        response = ollama.chat(model="mistral", messages=self.chatbot_memory)
        ai_response = response["message"]["content"]
        self.chatbot_memory.append({"role": "assistant", "content": ai_response})
        self.speak(ai_response)

    def process_command(self, query):
        """Process voice commands"""
        if "play" in query and "youtube" in query:
            video = query.replace("play", "").replace("on youtube", "").strip()
            self.play_youtube(video)

        elif "send message to" in query:
            contact = query.replace("send message to", "").split("saying")
            if len(contact) == 2:
                number = contact[0].strip()
                message = contact[1].strip()
                self.send_whatsapp_message(number, message)
            else:
                self.speak("Please specify the contact and the message.")

        elif "open" in query:
            app_name = query.replace("open", "").strip()
            self.launch_app(app_name)

        elif "search google for" in query:
            search_query = query.replace("search google for", "").strip()
            self.search_google(search_query)

        elif "wikipedia" in query:
            search_term = query.replace("wikipedia", "").strip()
            self.search_wikipedia(search_term)

        elif "time" in query:
            self.get_time()

        elif "date" in query:
            self.get_date()

        elif "joke" in query:
            self.tell_joke()

        elif "type" in query:
            self.type_text()

        elif "shut down" in query:
            self.speak("Shutting down the system.")
            os.system("shutdown /s /t 1")

        elif "exit" in query or "stop" in query:
            self.speak("Goodbye!")
            return False

        else:
            self.handle_unknown_query(query)

        return True

    def run(self):
        """Start the assistant"""
        self.speak("Hello! I'm your AI assistant. How can I assist you?")
        while True:
            query = self.listen()
            if query:
                if not self.process_command(query):
                    break

def main():
    assistant = VoiceAssistant()
    assistant.run()

if __name__ == "__main__":
    main()
