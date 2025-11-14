import os
import playsound
from gtts import gTTS


def robot_speak(robot_brain, is_selected):
    # print("Ciel: ", robot_brain)
    robot_mouth = gTTS(text = robot_brain, lang="vi", slow=is_selected)
    robot_mouth.save("./static/audio/sound.mp3")
    # playsound.playsound("./static/audio/sound.mp3", True)
    # os.remove("./static/audio/sound.mp3")
