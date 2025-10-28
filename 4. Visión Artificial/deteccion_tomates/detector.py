import os
import cv2
from xml.etree import ElementTree as ET # me permite trabajar archivos xml

xml_folder = "C:/Users/manui/OneDrive/Escritorio/High Tech Python/Proyecto ciclo 3/annotations"
image_folder = "C:/Users/manui/OneDrive/Escritorio/High Tech Python/Proyecto ciclo 3/banco"
output_folder = "C:/Users/manui/OneDrive/Escritorio/High Tech Python/Proyecto ciclo 3/output_folder"

# Crear carpeta donde se guardaran los objetos detectados
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print("Se creó el directorio")
else:
    print("El directorio ya existe")

# listar los archivos de la ruta
listar_archivos = os.listdir(xml_folder)

# Recorremos y leemos la ruta de cada uno de los elementos de la lista xml 
xml_files = []
for i in listar_archivos:
    if i.endswith(".xml"):
        xml_files.append(i)

# procesar cada archivo xml

for i in xml_files:
    xml_path = os.path.join(xml_folder, i) # Crear la ruta del archivo xml
    tree = ET.parse(xml_path) # leer y analizar el archivo xml completamente para que sea coherente
    root = tree.getroot() # obtener la ruta completa
    
    filename = root.find('filename').text # obtener el nombre del archivo de la imagen correspondiente
    image_path = os.path.join(image_folder, filename) # obtener la ruta del archivo de la imagen
    img = cv2.imread(image_path) # leer cada imagen de la ruta
    
    # extraer y procesar la informacion contenida en los archivos xml (dimensiones del cuadrado en donde está el tigre)
    for i in root.findall("object"):
        label = i.find("name").text 
        if label == "tomato":
            bndbox = i.find("bndbox")
            xmin = int(bndbox.find("xmin").text)
            ymin = int(bndbox.find("ymin").text)
            xmax = int(bndbox.find("xmax").text)
            ymax = int(bndbox.find("ymax").text)
            
        # Dibujar el cuadro delimitador
        cv2.rectangle(img, (xmin, ymin), (xmax, ymax), (255,0,0),2)
        
    # Guardar o mostrar la imagen con los tigres
    cv2.imshow("Tomate detectado", img)

    k = cv2.waitKey(0)
    if k == ord("s"):
        # Recortar el area de interes
        cropped_img = img[ymin:ymax, xmin:xmax]
        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, cropped_img)
    elif k == 27:
        break

cv2.destroyAllWindows()