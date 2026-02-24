import cv2
image=cv2.imread("cactus.jpg")
cv2.imshow("Original Version",image)

tlower=50
tupper=250
edge=cv2.Canny(image,tlower,tupper)
cv2.imshow("Edge Detected Version",edge)



cv2.waitKey(0)
cv2.destroyAllWindows()