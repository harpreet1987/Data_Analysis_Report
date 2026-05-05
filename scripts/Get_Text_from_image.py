from PIL import Image
import pytesseract

image_1 = 'Quote-1.jpg'

img_obj_1 = Image.open(image_1)

text_1 = pytesseract.image_to_string(img_obj_1)

print(text_1)
