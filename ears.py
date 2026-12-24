import os
import time
import sounddevice as sd
import soundfile as sf
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()
sarvam = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

def listen():
    input("Press Enter to speak...")
    sound = sd.rec(28 * 16000, samplerate=16000, channels=1, dtype="int16")
    begin = time.time()
    input("Listening... press Enter when you finish")
    sd.stop()
    length = int((time.time() - begin) * 16000)
    sf.write("patient.wav", sound[:length], 16000)    # keep only what you said

    with open("patient.wav", "rb") as file:
        answer = sarvam.speech_to_text.transcribe(
            file=file, model="saaras:v4", mode="transcribe",
        )
    return answer.transcript