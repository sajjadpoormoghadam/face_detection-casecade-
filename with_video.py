import numpy as np 
import matplotlib.pyplot as plt
import cv2

def face_detection(img):
    face_img = img.copy()
    gray = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)

    face_rect = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    number_of_people = len(face_rect)

    for (x, y, w, h) in face_rect:
        cv2.rectangle(face_img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.putText(
        face_img,
        f"People: {number_of_people}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    return face_img


face_cascade = cv2.CascadeClassifier("D:/Python/image_process/projects/face_detection(casecade)/models/haarcascade_frontalface_default.xml")
if face_cascade.empty():
    print("Error loading cascade file")
    exit()

# cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("D:/Python/image_process/projects/face_detection(casecade)/videos/test2.mp4")

# Get video properties
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Video Writer
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
output_path = "D:/Python/image_process/projects/face_detection(casecade)/videos/output_teat2.mp4"

out = cv2.VideoWriter(output_path,cv2.VideoWriter_fourcc(*'mp4v'),fps,(width, height))
while True : 
    ret , frame = cap.read()

    if ret == False :
        print("error camera") 
        break

    face = face_detection(frame)
    out.write(face)
    cv2.imshow("face_detection" , face) 
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()







