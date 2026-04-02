
import pyttsx3

# Motoru başlat

engine = pyttsx3.init()

# Parametreleri yapılandır

engine.setProperty('rate', 150)  # Konuşma hızı

engine.setProperty('volume', 0.9)  # Ses seviyesi

# Bir ses seç

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # 0 - erkek, 1 - kadın (sisteme bağlı)

# Seslendirilecek metin

text = "Hello"

# Metni seslendir

engine.say(text)

# Sentezi çalıştır

engine.runAndWait()
