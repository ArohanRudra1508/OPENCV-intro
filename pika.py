import cv2

# imread is used to read an image by passing the path of image as input

img = cv2.imread("pika.jpg", cv2.IMREAD_COLOR)

# There are 3 parameters to read an image -
#cv2.IMREAD_COLOR (1) => Specify to load the image in color
#cv2.IMREAD_GRAYSCALE (0) => Specify to load the image in grayscale / black & white
#cv2.IMREAD_UNCHANGED (-1) => Specify to load the image unchanged

# imshow is used to show the loading image in a new window with a title

cv2.imshow("Coloured", img)

# To hold thee window until the user presses a key on the keyboard

cv2.waitKey(0)

# delete / close the image window after the key pressed

cv2.destroyAllWindows()

gray_img = cv2.imread("pika.jpg", cv2.IMREAD_GRAYSCALE)

cv2.imshow("Grey Image", gray_img)

cv2.waitKey(0)

cv2.destroyAllWindows()

# Saving the image in the system after some change

'''import os

saveddirectory = "/Users/arohanrudra/Downloads"

gray_img = cv2.imread("pika.jpg", cv2.IMREAD_GRAYSCALE)

cv2.imshow("Grey Image", gray_img)

cv2.waitKey(0)

cv2.destroyAllWindows()

os.chdir(saveddirectory)

cv2.imwrite("pikachugrey", gray_img)

print("Successfully Saved!")'''

# print the image in different colour formats
B, G, R = cv2.split(img)
cv2.waitKey(0)

cv2.imshow("blue saturation image", B)

cv2.waitKey(0)

cv2.imshow("green saturation image", G)

cv2.waitKey(0)

cv2.imshow("red saturation image", R)

cv2.waitKey(0)

cv2.destroyAllWindows()