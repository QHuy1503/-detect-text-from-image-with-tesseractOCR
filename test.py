# import pyttsx3
# import keyboard  # Thư viện này giúp chúng ta theo dõi sự kiện từ bàn phím

# flag = True

# def read_paragraphs(text):
#     engine = pyttsx3.init()
#     voices = engine.getProperty('voices')
#     for voice in voices:
#         if 'vietnam' in voice.name.lower():
#             engine.setProperty('voice', voice.id)
#             break
    
#     # Chia văn bản thành các câu
#     sentences = text.split(".")
#     for sentence in sentences:
#         # Loại bỏ khoảng trắng ở đầu và cuối câu
#         sentence = sentence.strip()

#         # Kiểm tra nếu câu là rỗng
#         # if not sentence:
#         #     continue
        
#         # print(sentence)
#         # print("\n")
        
#         global flag
#         # # Đọc câu
#         # if flag == True:
#         engine.say(sentence)
#         print(sentence)
#         # while flag:
#         #     if keyboard.is_pressed('q'):
#         #         flag = False
#         #         print("Dừng đọc!")
#         #         return
#         flag = False
#         if flag == True:
#             engine.runAndWait()
#         # else:
#         #     engine.stop()
#         #     return
#         # # Kiểm tra xem người dùng có muốn dừng đọc không (bằng cách nhấn phím 'q')
        

# if __name__ == "__main__":
#     text = """
#     Đây là một ví dụ về chương trình sử dụng pyttsx3 để đọc từng câu trong một đoạn văn bản.
#     Chương trình sẽ chia đoạn văn thành các câu và đọc chúng một cách tuần tự.
#     Bạn có thể nhấn phím 'q' để dừng chương trình.
#     """

# read_paragraphs(text)

import pyttsx3
import threading
import time

def read_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def main():
    text = """
    Đây là một ví dụ về chương trình sử dụng pyttsx3 để đọc từng câu trong một đoạn văn bản.
    Chương trình sẽ chia đoạn văn thành các câu và đọc chúng một cách tuần tự.
    Bạn có thể nhấn phím 'q' để dừng chương trình.
    """

    # Tạo một luồng riêng biệt cho việc đọc văn bản
    read_thread = threading.Thread(target=read_text, args=(text,))
    read_thread.start()

    # Cho phép người dùng dừng đọc bằng cách nhấn phím 'q'
    while read_thread.is_alive():
        if input("Nhấn 'q' để dừng: ") == 'q':
            break
        time.sleep(0.1)  # Tránh chiếm quá nhiều tài nguyên CPU

    # Kết thúc luồng đọc văn bản khi cần thiết
    read_thread.join()

if __name__ == "__main__":
    main()