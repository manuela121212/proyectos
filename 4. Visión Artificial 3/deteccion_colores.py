import cv2
import imutils #permite procesamiento de imágenes y videos
import numpy as np

'''
capturamos la cámara que tenemos en el computador. Si dicha camara es la del computador o la web, lo más seguro es que sea 0.
Si hay varias cámaras conectadas se debe investigar si es la 1, 2, 3, etc
'''
capture = cv2.VideoCapture(0) 

'''
configuramos las propiedades de una captura de video en openCV. Con esto establecemos la resolución 
'''
capture.set(2,340) #define el ancho del cuadro de video y 640 pixeles
capture.set(4,480) #define el largo del cuadro de video y 480 pixeles

'''
Hacemos un ciclo while para que la cámara siempre esté encendida
'''
while True:
    #letura: valor bool que indica si la lectura del cuadro de video fue existoso
    #frame: es el cuadro de video que se lee

    lectura, frame = capture.read() #lee el cuadro de video

    #código para detectar los colores
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) #h: hue, s: saturation, v: value (brillo)

    #definimos el color

    #AZUL
    azul_oscuro = np.array([90, 60, 50])
    azul_claro = np.array([121, 255, 255])

    #definir la máscara (caras de la figura)
    cara_azul = cv2.inRange(hsv, azul_oscuro, azul_claro)

    #definir el contorno
    contorno_azul = cv2.findContours(cara_azul, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contorno_azul = imutils.grab_contours(contorno_azul)

    #ciclo for para encontrar el area del objeto
    for i in contorno_azul:
        area_azul = cv2.contourArea(i)
        if area_azul > 5000:
            cv2.drawContours(frame, [i], -1, (121, 255, 255), 3)
            m = cv2.moments(i) #para definir las coordenadas
            ix = int(m['m10']/m['m00'])
            iy = int(m['m01']/m['m00'])
            #dibujamos un círculo en el centro de la imagen detectada
            cv2.circle(frame, (ix, iy), 7, (121, 255, 255), -1)
            cv2.putText(frame, "Azul", (ix-50, iy-50), cv2.FONT_ITALIC, 2, (255, 255, 255), 2)
            
    #VERDE
    verde_oscuro = np.array([40, 70, 80])
    verde_claro = np.array([70, 255, 255])

    #definir la máscara (caras de la figura)
    cara_verde = cv2.inRange(hsv, verde_oscuro, verde_claro)

    #definir el contorno
    contorno_verde = cv2.findContours(cara_verde, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contorno_verde = imutils.grab_contours(contorno_verde)

    #ciclo for para encontrar el area del objeto
    for i in contorno_verde:
        area_verde = cv2.contourArea(i)
        if area_verde > 9000:
            cv2.drawContours(frame, [i], -1, (70, 255, 0), 3)
            m = cv2.moments(i) #para definir las coordenadas
            ix = int(m['m10']/m['m00'])
            iy = int(m['m01']/m['m00'])
            #dibujamos un círculo en el centro de la imagen detectada
            cv2.circle(frame, (ix, iy), 7, (70, 255, 0), -1)
            cv2.putText(frame, "Verde", (ix-50, iy-50), cv2.FONT_ITALIC, 2, (255, 255, 255), 2)
    
    #ROJO
    
    rojo_oscuro = np.array([0, 50, 120])
    rojo_claro = np.array([10, 255, 255])

    

    #definir la máscara (caras de la figura)
    cara_roja = cv2.inRange(hsv, rojo_oscuro, rojo_claro)

    #definir el contorno
    contorno_rojo = cv2.findContours(cara_roja, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contorno_rojo = imutils.grab_contours(contorno_rojo)

    #ciclo for para encontrar el area del objeto
    for i in contorno_rojo:
        area_roja = cv2.contourArea(i)
        if area_roja > 5000:
            cv2.drawContours(frame, [i], -1, (10, 255, 255), 3)
            m = cv2.moments(i) #para definir las coordenadas
            ix = int(m['m10']/m['m00'])
            iy = int(m['m01']/m['m00'])
            #dibujamos un círculo en el centro de la imagen detectada
            cv2.circle(frame, (ix, iy), 7, (10, 255, 255), -1)
            cv2.putText(frame, "Rojo", (ix-50, iy-50), cv2.FONT_ITALIC, 2, (255, 255, 255), 2)

    #AMARILLO
    
    am_oscuro = np.array([25, 70, 120])
    am_claro = np.array([30, 255, 255])

    #definir la máscara (caras de la figura)
    cara_am = cv2.inRange(hsv, am_oscuro, am_claro)

    #definir el contorno
    contorno_am = cv2.findContours(cara_am, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contorno_am = imutils.grab_contours(contorno_am)

    #ciclo for para encontrar el area del objeto
    for i in contorno_am:
        area_am = cv2.contourArea(i)
        if area_am > 5000:
            cv2.drawContours(frame, [i], -1, (30, 255, 255), 3)
            m = cv2.moments(i) #para definir las coordenadas
            ix = int(m['m10']/m['m00'])
            iy = int(m['m01']/m['m00'])
            #dibujamos un círculo en el centro de la imagen detectada
            cv2.circle(frame, (ix, iy), 7, (30, 255, 255), -1)
            cv2.putText(frame, "Amarillo", (ix-50, iy-50), cv2.FONT_ITALIC, 2, (255, 255, 255), 2)

    cv2.imshow('video', frame) #muestra el cuadro de video

    x = cv2.waitKey(1) #espera un milisegundo para detectar si se ha presionado una tecla

    if x == 27: #código ascii de la tecla ESC
        break

capture.release() #libera el objeto capture y cualquier recurso relacionado a él
cv2.destroyAllWindows() #cierra todas las ventanas creadas por openCV




