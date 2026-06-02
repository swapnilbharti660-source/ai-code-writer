from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTextEdit,
    QLineEdit, QPushButton
)
import pyttsx3
from datetime import datetime

class ClaudeStyleAI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" Code Writer AI 🤖💻")
        self.setGeometry(250, 100, 600, 700)

        # Layout
        self.layout = QVBoxLayout()

        # Chat display (like AI chat)
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.chat.setStyleSheet("font-size:14px;")

        # Input box
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Ask anything... (e.g. write python code for login system)")

        # Send button
        self.send_btn = QPushButton("Ask AI")
        self.send_btn.clicked.connect(self.handle_prompt)

        # Add widgets
        self.layout.addWidget(self.chat)
        self.layout.addWidget(self.input_box)
        self.layout.addWidget(self.send_btn)

        self.setLayout(self.layout)

        # Voice engine
        self.engine = pyttsx3.init()

        self.chat.append("🤖 AI: Hello! I am Code Writer AI. Ask me anything about code.\n")

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def handle_prompt(self):
        prompt = self.input_box.text().strip().lower()

        if not prompt:
            return

        self.chat.append(f"\n👤 You: {prompt}")
        self.input_box.clear()

        response = self.generate_response(prompt)

        self.chat.append(f"\n🤖 AI:\n{response}\n")
        self.speak("Here is your response")

    def generate_response(self, prompt):

        # LOGIN SYSTEM
        if "login" in prompt:
            return """Here is a simple Python login system:

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Login Failed")"""

        # CALCULATOR
        elif "calculator" in prompt:
            return """Python Calculator:

def calc():
    a = int(input("Enter A: "))
    b = int(input("Enter B: "))

    print("Add:", a+b)
    print("Sub:", a-b)
    print("Mul:", a*b)
    print("Div:", a/b)

calc()"""

        # LOOP / PATTERN
        elif "pattern" in prompt or "loop" in prompt:
            return """Pattern Program:

for i in range(1, 6):
    print("* " * i)"""

        # PRIME
        elif "prime" in prompt:
            return """Prime Number Check:

num = int(input("Enter number: "))

for i in range(2, num):
    if num % i == 0:
        print("Not Prime")
        break
else:
    print("Prime Number")"""

        # DATE TIME
        elif "time" in prompt:
            return f"Current time is: {datetime.now().strftime('%H:%M:%S')}"

        # DEFAULT (Claude style response)
        else:
            return f"""I understand your request.

You asked: "{prompt}"

Right now I can generate Python basics like:
- login system
- calculator
- loops/patterns
- prime number programs

👉 Try more specific prompt like:
"write python login system" or "calculator program"
"""

app = QApplication([])
window = ClaudeStyleAI()
window.show()
app.exec()