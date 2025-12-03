import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
print('Available voices:')
for i, v in enumerate(voices):
    print(i, v.id, v.name)

engine.say('Hello. This is a test from pyttsx3. If you hear this, text to speech works.')
engine.runAndWait()
print('Done speaking')
