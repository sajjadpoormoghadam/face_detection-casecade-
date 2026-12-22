import numpy as np 
import matplotlib.pyplot as plt
import cv2

def face_detection(img):
    face_img = img.copy()
    gray = cv2.cvtColor(face_img , cv2.COLOR_BGR2GRAY)
    face_rect = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

    for (x, y, w, h) in face_rect:
        cv2.rectangle(face_img, (x, y), (x + w, y + h), (255, 255, 255), 10)

    return face_img


face_cascade = cv2.CascadeClassifier("D:/Python/image_process/projects/face_detection(casecade)/models/haarcascade_frontalface_default.xml")
if face_cascade.empty():
    print("Error loading cascade file")
    exit()
cap = cv2.VideoCapture(0)

while True : 
    ret , frame = cap.read()

    if ret == False :
        print("error camera") 
        break

    face = face_detection(frame)

    cv2.imshow("face_detection" , face)    
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()







