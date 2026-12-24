import time
from dotenv import load_dotenv
from slots import free_slots, start, end, book
from google import genai
from google.genai import types
from datetime import datetime
from slots import free_slots, start, end
from slots import free_slots, start, end, book, cancel
from voice import speak
from ears import listen
from database import booked_times                              # NEW

load_dotenv()
client = genai.Client()

def check_slots(date: str) -> list[str]:
    """Gets the free appointment times for a date, like 2027-01-04."""
    print("[checking", date + "]")
    return free_slots(start, end, 15, booked_times(date))

today = datetime.now().strftime("%A, %Y-%m-%d")
# NEW: the job description
rules = f"""
Reply in short, simple sentences.
If the patient writes in English, reply in English.
Otherwise reply in Hinglish, using only English letters (a-z).
Never use Hindi script. Write "Aapki booking ho gayi hai", not "आपकी बुकिंग हो गई है".
Today is {today}.
Never guess free times. Always use check_slots.
You are a receptionist at a doctor's clinic.
You only help with appointments.
Never give medical advice or suggest medicines.
In an emergency, tell the patient to call 112.
To book, ask for the date, time, name and phone number.
Before booking, repeat the details and wait for a yes.
Only say it is booked if the book tool says so.
To cancel, ask for the date, time and phone number.
Before cancelling, repeat the details and wait for a yes.
Only say it is cancelled if the cancel tool says so.
Ask for only one thing at a time.
Read the phone number back digit by digit and ask if it is correct.
If it does not have 10 digits, ask for it again.
"""

config = types.GenerateContentConfig(system_instruction=rules,tools=[check_slots,book,cancel])   # NEW

chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)   # CHANGED

while True:
    try:
        message = listen()              # get the patient's words
        print("You:", message)
        if not message:
            continue                  # heard nothing, so try again
        reply = chat.send_message(message)
        print("AI:", reply.text)
        speak(reply.text)
    except Exception as error:
        print("[Error:", error, "]")