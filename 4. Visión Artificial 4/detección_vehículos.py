import cv2

face_cascade = cv2.CascadeClassifier('cars.xml') #función para analizar videos en tiempo real

cap = cv2.VideoCapture('video2.mp4')

while True:
    _, img = cap.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #detección de carros
    '''
    1.1: reduce la imagen en un 10% en cada iteración y ayuda a que se detecten más carros
    5: significa que un área candidata necesita al menos 5 vecinos para ser considerada rostro
    '''
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    #dibujamos un rectángulo alrededor del objeto
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x,y), (x+w, y+h), (255,0,0), 2)

    #mostrar la imagen con el objeto detectado
    cv2.imshow('img', img)

    k = cv2.waitKey(30)
    if k == 27:
        break

#liberar la cámara
cap.release()
cv2.destroyAllWindows()








