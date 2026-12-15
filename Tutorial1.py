"""Read, display and save an image"""

import cv2
#convert image to grayscale image
img1 = cv2.imread("cat.jpg",cv2.IMREAD_GRAYSCALE)
cv2.imshow("Image1",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()