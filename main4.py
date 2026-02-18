import cv2
image=cv2.imread("pikachu.png")
cv2.imshow("Original Image",image)

tLower=50
tUpper=250
edge=cv2.Canny(image,tLower,tUpper)
cv2.imshow("Edge Detected Image",edge)



cv2.waitKey(0)
cv2.destroyAllWindows()