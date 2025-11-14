import pytesseract
import cv2
import numpy as np
import matplotlib.pyplot as plt

def img_to_string(img_path):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    image_path = img_path
    img = cv2.imread(image_path)
   
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], np.float32)
    sharpened_image = cv2.filter2D(img, -1, kernel=kernel)
    # cv2.imshow('anh sau chinh net', sharpened_image)
    
    img = cv2.cvtColor(sharpened_image, cv2.COLOR_BGR2RGB)
    # cv2.imshow('anh sau khi chuyen xam', img) 
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()
    custom_config = r'--oem 3 --psm 3'  # Ví dụ: Sử dụng mode OEM 3 và PSM 3
    text = pytesseract.image_to_string(img, lang="vie", config=custom_config)
    return text




# result = img_to_string("./images/imgtest1.png")
# print(result)