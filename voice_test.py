import speech_recognition as sr

# Initialize the recognizer
recognizer = sr.Recognizer()

# Use the microphone as the audio source
with sr.Microphone() as source:
  recognizer.adjust_for_ambient_noise(source)  # adjust for ambient noise
  print("Please say something...")
  audio = recognizer.listen(source)  # save the audio input from the microphone

try:
  text = recognizer.recognize_google(audio)  # convert the audio to text using Google's speech recognition
  print("You said: " + text)
except sr.UnknownValueError:
  print("Google Speech Recognition could not understand the audio")