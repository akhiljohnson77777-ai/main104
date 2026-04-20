import cv2
import os

path = "example.jpg"

if not os.path.exists(path):
    print("File not found:", path)
    exit()

image = cv2.imread(path)

if image is None:
    print("Error loading image")
    exit()

small = cv2.resize(image, (200, 200))
medium = cv2.resize(image, (400, 400))
large = cv2.resize(image, (600, 600))

cv2.imshow("Small", small)
cv2.imshow("Medium", medium)
cv2.imshow("Large", large)

cv2.imwrite("input_image_small.jpg", small)
cv2.imwrite("input_image_medium.jpg", medium)
cv2.imwrite("input_image_large.jpg", large)

cv2.waitKey(0)
cv2.destroyAllWindows()