import ollama

class AIChat:
    def __init__(self):
        self.messages = []

    def chat(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        response = ollama.chat(model="mistral", messages=self.messages)
        ai_response = response["message"]["content"]
        self.messages.append({"role": "assistant", "content": ai_response})
        return ai_response

if __name__ == "__main__":
    chatbot = AIChat()
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "stop"]:
            print("Goodbye!")
            break
        response = chatbot.chat(user_input)
        print("AI:", response)
