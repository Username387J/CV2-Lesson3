import cv2
image=cv2.imread("pikachu.png")
cv2.imshow("Original Image",image)

rotateImg1=cv2.rotate(image,cv2.ROTATE_90_CLOCKWISE)
cv2.imshow("90* Rotated Image",rotateImg1)

rotateImg2=cv2.rotate(image,cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imshow("90* CounterclockWise Image",rotateImg2)

rotateImg3=cv2.rotate(image,cv2.ROTATE_180)
cv2.imshow("Upside Down Image",rotateImg3)


cv2.waitKey(0)
cv2.destroyAllWindows()