import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

def get_voice_input():
    model = Model("vosk-model-small-en-us-0.15")
    recognizer = KaldiRecognizer(model, 16000)

    print("\n🎤 Speak now... (Stop speaking when done)")

    with sd.InputStream(samplerate=16000, channels=1, dtype='int16') as stream:
        while True:
            data, _ = stream.read(4000)
            data_bytes = data.tobytes()  # ✅ This will always work here
            if recognizer.AcceptWaveform(data_bytes):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").strip()
                print("📝 Recognized:", text)
                return text
