import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 145)   # slightly slower, deeper
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")
for v in voices:
    if "female" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

text = "Hi, this is Sonakshi speaking. Stay strong, stay confident!"
engine.save_to_file(text, "sonakshi_style_voice.mp3")
engine.runAndWait()

