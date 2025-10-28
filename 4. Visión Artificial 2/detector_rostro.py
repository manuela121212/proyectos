import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

cap = cv2.VideoCapture(0)

while True:
    _, img = cap.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    scaleFactor = 1.1
    minNeighbors = 5
    minSize = (30, 30)
    maxSize = (300, 300)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=scaleFactor, minNeighbors=minNeighbors, minSize=minSize, maxSize=maxSize)

    for (x,y,w,h) in faces:
        cv2.rectangle(img, (x,y), (x+w, y+h), (255,0,0), 2)
        cv2.putText(img, "Rostro detectado", (x-50, y-50), cv2.FONT_ITALIC, 0.5, (255, 0, 0), 2)
    
    cv2.imshow('Video', img)

    k = cv2.waitKey(30)
    if k == 27:
        break
