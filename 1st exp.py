
import cv2

img = cv2.imread(r'C:\Users\bhavy\OneDrive\文档\CV LAB\photo.jpg')

if img is None:
    print("Image loading failed")
else:
    print("Image loaded successfully")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
