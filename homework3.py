import cv2
image=cv2.imread("cactus.jpg")
cv2.imshow("Original Version",image)

angledImage1=cv2.rotate(image,cv2.ROTATE_90_CLOCKWISE)
cv2.imshow("90 Degree",angledImage1)

angledImage2=cv2.rotate(image,cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imshow("90 Degree Counterclockwise",angledImage2)

angledImage3=cv2.rotate(image,cv2.ROTATE_180)
cv2.imshow("Upside Down ",angledImage3)


cv2.waitKey(0)
cv2.destroyAllWindows()