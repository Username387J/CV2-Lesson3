import cv2

image=cv2.imread("pikachu.png")
cv2.imshow("Original Image",image)
hsvImg=cv2.cvtColor(image,cv2.COLOR_BGR2HSV)
cv2.imshow("HSV Image",hsvImg)



cv2.waitKey(0)
cv2.destroyAllWindows()