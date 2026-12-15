"""Read, display and save an image"""

import cv2

#read the image
img1 = cv2.imread("cat.jpg")

#type of the img1
#print(type(img1))

#cv2.imshow("Original image",img1)
#waitKey(milliSeconds)
#cv2.waitKey(3000)

"""
if no time limit is required then use:
cv2.waitKey(0)
cv2.destroyAllWindows()
"""

#to show the image as grayscale image
img2 = cv2.imread("cat.jpg",0)
cv2.imshow("GrayScaleImage",img2)
cv2.imwrite("cat_gray.png",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()


