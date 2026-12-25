<p align="center">
  <img src="assets/banner.svg" alt="OPDial, the voice receptionist for clinics" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-6366F1?style=for-the-badge&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/Google-Gemini-8B5CF6?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini">
  <img src="https://img.shields.io/badge/Sarvam_AI-Voice-A855F7?style=for-the-badge" alt="Sarvam AI voice">
  <img src="https://img.shields.io/badge/MongoDB-Database-4F46E5?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB">
  <img src="https://img.shields.io/badge/Status-Working_prototype-0F766E?style=for-the-badge" alt="Status: working prototype">
</p>

<p align="center">
  <a href="#what-it-does">What it does</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#limitations">Limitations</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

**OPDial** (OPD + dial) is a voice AI receptionist for clinics. A patient speaks in Hindi, Hinglish or English, and OPDial checks the real free times, books or cancels the appointment, and replies aloud.

Many small clinics take bookings by phone, so a busy receptionist can mean a missed patient. OPDial is built to answer those calls. Today it runs as a **working prototype on a laptop**, using the microphone and speakers. Connecting it to a phone number is on the [roadmap](#roadmap).

## What it does

- **Listens** to the patient and turns speech into text
- **Understands** natural requests such as "kal subah ka time hai?"
- **Checks** free 15-minute slots in the database, so it doesn't have to guess
- **Books** an appointment after repeating the details and asking for a yes
- **Cancels** a booking when the date, time and phone number match
- **Speaks** its reply in a natural Indian voice
- **Stays in its role:** it is told not to give medical advice, and to direct emergencies to 112

<p align="center">
  <img src="assets/conversation.svg" alt="Example call: a made-up patient asks for 7 January, OPDial checks the slots, confirms the details and books 11:30" width="100%">
</p>

## How it works

<p align="center">
  <img src="assets/architecture.svg" alt="The patient's speech goes to ears.py, then agent.py, which calls the booking rules in slots.py and MongoDB, and voice.py speaks the reply" width="100%">
</p>

**The main design choice: the AI handles the conversation, and Python makes the decisions.** Gemini works out what the patient wants and calls a function. It cannot book a slot that the code says is taken.

```mermaid
sequenceDiagram
    actor P as Patient
    participant A as agent.py (Gemini)
    participant S as slots.py (rules)
    participant D as MongoDB
    P->>A: "7 January ko 11:30 baje"
    A->>S: check_slots(date)
    S->>D: Which times are booked?
    D-->>S: Booked times
    S-->>A: Free times
    A-->>P: Repeats the details and asks for a yes
    P->>A: "Haan"
    A->>S: book(date, time, name, phone)
    S->>D: Save if the slot is still free
    D-->>S: Saved
    S-->>A: Booked
    A-->>P: "Aapki booking ho gayi hai"
```

### Built-in checks

<p align="center">
  <img src="assets/safety.svg" alt="Four checks in code: no double booking, no past bookings, valid 10-digit phone numbers, and cancelling only when date, time and phone match" width="100%">
</p>

### Tech stack

| Part | Tool |
|---|---|
| Language | Python |
| Conversation and tool calling | Google Gemini |
| Speech to text | Sarvam AI, Saaras v4 |
| Text to speech | Sarvam AI, Bulbul v4 Flash |
| Database | MongoDB with PyMongo |
| Microphone recording | sounddevice and soundfile |

### Project structure

```text
opdial/
├── agent.py       # The brain: rules, tools and the conversation loop
├── slots.py       # Free slots, booking and cancelling
├── database.py    # Saves, reads and deletes bookings in MongoDB
├── ears.py        # Records the microphone and returns text
├── voice.py       # Turns the reply into speech and plays it
├── assets/        # README graphics
├── requirements.txt
├── .env.example   # Shows which keys are needed
└── README.md
```

## Getting started

### You need

- Windows (audio playback uses `winsound`)
- Python 3
- [MongoDB Community Server](https://www.mongodb.com/try/download/community), running on `localhost:27017`
- A [Gemini API key](https://aistudio.google.com/api-keys)
- A [Sarvam AI API key](https://dashboard.sarvam.ai)
- A microphone and speakers

### Set it up

**1. Get the code**

```powershell
git clone https://github.com/sraj041100/opdial.git
cd opdial
```

**2. Install the packages**

```powershell
py -m pip install -r requirements.txt
```

**3. Add your keys.** Copy `.env.example`, name the copy `.env`, and fill in your keys:

```env
GEMINI_API_KEY=your_gemini_key
SARVAM_API_KEY=your_sarvam_key
```

Never commit this file. It is already listed in `.gitignore`.

**4. Start OPDial**

```powershell
py agent.py
```

### Talk to it

1. Press **Enter** and speak.
2. Press **Enter** again when you finish.
3. Listen to the reply, then repeat.
4. Press **Ctrl + C** to stop.

Try saying:

| Say this | What happens |
|---|---|
| "Kal kaunse time free hain?" | Checks the free slots |
| "7 January ko saadhe gyarah baje appointment chahiye" | Starts a booking |
| "Mujhe apni booking cancel karni hai" | Starts a cancellation |

MongoDB creates the `clinic` database and `appointments` collection by itself.

## Limitations

OPDial is a prototype and is **not ready for real patients**. Use made-up names and numbers only.

- It runs on a laptop and isn't connected to a phone line yet.
- Turns are controlled with the Enter key, and replies can take a few seconds.
- It supports one doctor, with the same hours (09:00 to 13:00) every day.
- Callers aren't verified. Anyone who knows a booking's date, time and phone number could cancel it.
- Speech is sent to Sarvam AI and text to Google Gemini. Google may use free-tier content to improve its products.

## Roadmap

<p align="center">
  <img src="assets/roadmap.svg" alt="Done: booking rules and MongoDB, AI agent with tools, voice on a laptop. Planned: hands-free and faster replies, real phone number, staff page and clinic trial" width="100%">
</p>

- [x] Slot rules, booking and cancelling with MongoDB
- [x] AI agent that calls the booking functions
- [x] Spoken conversation on a laptop
- [ ] Hands-free listening, interruptions and faster replies
- [ ] A real phone number
- [ ] Caller verification, a staff page and a clinic trial

## Author

**Shivam Raj**

[GitHub](https://github.com/sraj041100) · [LinkedIn](https://www.linkedin.com/in/sraj04) · [Portfolio](https://www.shivamraj.in)
