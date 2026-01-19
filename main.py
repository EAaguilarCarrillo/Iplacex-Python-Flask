from flask import Flask, render_template, request
import threading
import webbrowser

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    if request.method == "POST":
        try:
            n1 = float(request.form.get("nota1", ""))
            n2 = float(request.form.get("nota2", ""))
            n3 = float(request.form.get("nota3", ""))
            asistencia = float(request.form.get("asistencia", ""))
            if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70 and 0 <= asistencia <= 100):
                error = "Valores fuera de rango"
            else:
                promedio = round((n1 + n2 + n3) / 3, 2)
                estado = "Aprobado" if promedio >= 40 and asistencia >= 75 else "Reprobado"
                resultado = {"promedio": promedio, "estado": estado}
        except:
            error = "Ingresa valores numéricos válidos"
    return render_template("ejercicio1.html", resultado=resultado, error=error)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    error = None
    if request.method == "POST":
        nombre1 = request.form.get("nombre1", "").strip()
        nombre2 = request.form.get("nombre2", "").strip()
        nombre3 = request.form.get("nombre3", "").strip()
        if not nombre1 or not nombre2 or not nombre3:
            error = "Ingresa los tres nombres"
        elif len({nombre1.lower(), nombre2.lower(), nombre3.lower()}) < 3:
            error = "Los nombres deben ser diferentes"
        else:
            lista = [(nombre1, len(nombre1)), (nombre2, len(nombre2)), (nombre3, len(nombre3))]
            mayor = max(lista, key=lambda x: x[1])
            resultado = {"nombre": mayor[0], "longitud": mayor[1]}
    return render_template("ejercicio2.html", resultado=resultado, error=error)

if __name__ == "__main__":
    def abrir():
        webbrowser.open_new("http://127.0.0.1:5000/")
    threading.Timer(1.0, abrir).start()
    app.run(debug=True, use_reloader=False)
