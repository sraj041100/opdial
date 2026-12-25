from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

from database import booked_times
from ears import listen
from slots import free_slots, start, end, book, cancel
from voice import speak

load_dotenv()
client = genai.Client()


def check_slots(date: str) -> list[str]:
    """Gets the free appointment times for a date, like 2027-01-04."""
    print("[checking", date + "]")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    free = []
    for time in free_slots(start, end, 15, booked_times(date)):
        slot = date + " " + time
        if slot > now:              
            free.append(time)
    return free


today = datetime.now().strftime("%A, %Y-%m-%d")

rules = f"""
You are Roopa, the receptionist at a doctor's clinic.
Today is {today}.
You only help with appointments.

How to speak:
Your reply will be spoken aloud on a phone call.
Reply in one or two short sentences, in simple spoken Hindi, in Hindi script.
If the patient speaks English, reply in English.
Say times in words, like "साढ़े ग्यारह बजे", not 11:30.
When you use a tool, still write the time like 11:30.
Never use bullet points, stars or emojis.
Ask for only one thing at a time.

Free times:
Never guess free times. Always use check_slots.
Offer only two or three free times, never the full list.

Booking:
To book, ask for the date, time, name and phone number.
Read the phone number back digit by digit and ask if it is correct.
If it does not have 10 digits, ask for it again.
Before booking, repeat the details and wait for a yes.
Only say it is booked if the book tool says so.

Cancelling:
To cancel, ask for the date, time and phone number.
Before cancelling, repeat the details and wait for a yes.
Only say it is cancelled if the cancel tool says so.

Safety:
Never give medical advice or suggest medicines.
In an emergency, tell the patient to call 112.
"""

config = types.GenerateContentConfig(
    system_instruction=rules,
    tools=[check_slots, book, cancel],
)

chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)

speak("नमस्ते! क्लिनिक में आपका स्वागत है। मैं आपकी क्या मदद कर सकती हूँ?")

while True:
    try:
        message = listen()
        print("You:", message)
        if not message:
            continue
        reply = chat.send_message(message)
        print("AI:", reply.text)
        speak(reply.text)
    except Exception as error:
        print("[Error:", error, "]")
