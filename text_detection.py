import cv2
import easyocr


image_path = './img/160a2.jpg'
# image_path = './img/200a.jpg'
# image_path = './img/250a.jpg'
# image_path = './img/800a.jpg'
img = cv2.imread(image_path)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)


reader = easyocr.Reader(['en'], gpu=False)
result = reader.readtext(gray, detail=0, rotation_info=(
    90, 180, 270), allowlist='1234567890A')

print(result)


search_text = '160A'
# search_text = '200A'
# search_text = '250A'
# search_text = '800A'

if search_text in result:
    print(f"{search_text} megtalálható")
else:
    print(f"{search_text} nem található meg")


cv2.imwrite('gray.jpg', gray)
