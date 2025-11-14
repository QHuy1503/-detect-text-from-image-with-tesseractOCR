
import pyttsx3

# engine = pyttsx3.init()
# # Thiết lập giọng đọc
# voices = engine.getProperty('voices')
# # engine.setProperty('voice', voices[0].id)  # Sử dụng giọng đọc đầu tiên
# for voice in voices:
#     if 'vietnam' in voice.name.lower():  
#         engine.setProperty('voice', voice.id)
#         break
# engine.setProperty('rate', 100)
# engine.setProperty('volume', 0.7) 
# text = "Xin chào, đây là giọng nói của tôi"
# engine.say(text)
# engine.runAndWait()

def robot_speak_v2(rate, volume, text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'vietnam' in voice.name.lower():  
            engine.setProperty('voice', voice.id)
            break
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume) 
    
    engine.say(text)
    engine.startLoop(False)

    # Gọi engine.iterate() để xử lý các sự kiện trong vòng lặp
    while engine.isBusy():
        engine.iterate()

    # Dừng ngay lập tức
    engine.stop()
    
    # engine.runAndWait()
    
    
# text = "Xin chào, đây là giọng nói của tôi"    
# robot_speak_v2(rate=100, volume=0.6, text=text)