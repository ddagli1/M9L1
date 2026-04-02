import pyttsx3

# Motoru başlat
engine = pyttsx3.init()

# Parametreleri yapılandır
engine.setProperty('rate', 150)    # Konuşma hızı
engine.setProperty('volume', 0.9)  # Ses seviyesi

# Ses seçeneklerini listele ve ayarla
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) 

print("--- Metin Seslendirme Programı ---")
print("Çıkmak için 'q' tuşuna basın.")

while True:
    # Kullanıcıdan metin al
    user_text = input("\nSeslendirilmesini istediğiniz metni yazın: ")

    # Çıkış kontrolü
    if user_text.lower() == 'q':
        print("Program kapatılıyor...")
        break

    # Metni seslendir
    if user_text.strip(): # Boş giriş kontrolü
        engine.say(user_text)
        engine.runAndWait()
    else:
        print("Lütfen geçerli bir metin girin.")
