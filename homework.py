import cv2
image=cv2.imread("cactus.jpg")
cv2.imshow("Original Image",image)

greyImage=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("Greyscale Image",greyImage)



cv2.waitKey(0)
cv2.destroyAllWindows()
