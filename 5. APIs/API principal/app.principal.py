from flask import Flask, render_template, redirect, jsonify, request
import requests

app = Flask(__name__)

#url de la api externa
API_EXTERNA_URL = 'http://127.0.0.1:5001'

@app.route('/')
def index():
    #obtener los archivos desde la api externa
    respuesta = requests.get(f'{API_EXTERNA_URL}/files') 
    if respuesta.status_code == 200:
        archivos = respuesta.json()
    else:
        archivos = []
    return render_template('index (1).html', lista_archivos = archivos)

@app.route('/descargar')
def descargar(nombre):
    return redirect(f'{API_EXTERNA_URL}/download/{nombre}')

@app.route('/eliminar/<nombre>', methods=['POST'])
def eliminar(nombre):
    respuesta = requests.delete(f"{API_EXTERNA_URL}/delete/{nombre}")
    if respuesta.status_code == 200:
        return redirect("/")
    else:
        return "Error al eliminar el archivo", 500
    
@app.route('/actualizar/<nombre>', methods=['POST'])
def actualizar(nombre):
   
    nuevo_nombre = request.form.get('nuevo_nombre')

    if not nuevo_nombre:
        return redirect('/')
    
    datos = {'nuevo_nombre':nuevo_nombre}

    try:
        respuesta = requests.put(f"{API_EXTERNA_URL}/update/{nombre}", json=datos)
        #return jsonify(respuesta.json()),respuesta.status_code
        return redirect("/")
    
    except Exception as e:
        return jsonify({'error':str(e)}),500
        

if __name__ == '__main__':
    app.run(debug=True)

