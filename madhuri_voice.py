import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")
for v in voices:
    if "female" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

text = "Hello, it’s a beautiful day today. Keep smiling!"
engine.save_to_file(text, "madhuri_style_voice.mp3")
engine.runAndWait()
