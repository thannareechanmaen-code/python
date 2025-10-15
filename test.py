# pip install opencv-python
# pip install pytesseract
# pip install numpy

import cv2
import pytesseract
import numpy as np

pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

image_filename = "image.jpg"
image = cv2.imread(image_filename)

#  เพิ่มความละเอียด (ขยาย 4 เท่า)
scale_percent = 400
width = int(image.shape[1] * scale_percent / 100)
height = int(image.shape[0] * scale_percent / 100)
image = cv2.resize(image, (width, height), interpolation=cv2.INTER_CUBIC)

#  แปลงเป็นขาวดำ
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#  ลดนอยซ์
gray_image = cv2.GaussianBlur(gray_image, (3, 3), 0)

#  เพิ่มความคม
kernel = np.array([[0, -1, 0],
                   [-1, 5,-1],
                   [0, -1, 0]])
sharpened = cv2.filter2D(gray_image, -1, kernel)

#  ทำให้ตัวอักษรชัด
enhanced = cv2.adaptiveThreshold(sharpened, 255,
                                 cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY, 31, 2)

#  OCR
text = pytesseract.image_to_string(enhanced, lang='tha')
print("ข้อความที่อ่านได้:\n", text)

#  แสดงผล
cv2.imshow("Original Image", image)
cv2.imshow("Enhanced Image", enhanced)
cv2.waitKey(0)
cv2.destroyAllWindows()
