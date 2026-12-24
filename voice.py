import os
import winsound
from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save

load_dotenv()
sarvam = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

def speak(text):
    audio = sarvam.text_to_speech.convert(
        text=text,
        language_code="hi-IN",
        model="bulbul:v4-flash",
        speaker="roopa_hi_companion",
        pace=1,
        speech_sample_rate=24000,
    )
    save(audio, "reply.wav")
    winsound.PlaySound("reply.wav", winsound.SND_FILENAME)

speak("Namaste! Clinic mein aapka swagat hai.")
speak("नमस्ते! क्लिनिक में आपका स्वागत है।")
speak("Aapki booking 11:30 baje ho gayi hai.")