import hmac
from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000
USUARIOS = {
    "juan": ("admin", "Administrador"),
    "pepe": ("user", "Usuario"),
}


def calcular_compra(edad: int, tarros: int) -> tuple[int, int | float, int | float]:
    """Calcula total sin descuento, descuento y total a pagar según la edad."""
    total_sin_descuento = tarros * PRECIO_TARRO
    if 18 <= edad <= 30:
        porcentaje = 0.15
    elif edad > 30:
        porcentaje = 0.25
    else:
        porcentaje = 0

    descuento = total_sin_descuento * porcentaje
    total_pagar = total_sin_descuento - descuento
    return total_sin_descuento, descuento, total_pagar


def verificar_credenciales(nombre: str, password: str) -> str:
    """Verifica usuario y contraseña contra los registros definidos."""
    credencial = USUARIOS.get(nombre)
    if credencial and hmac.compare_digest(credencial[0], password):
        return f"Bienvenido {credencial[1]} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    valores = {"nombre": "", "edad": "", "tarros": ""}

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_str = request.form.get("edad", "").strip()
        tarros_str = request.form.get("tarros", "").strip()

        if not nombre:
            error = "Por favor, ingresa tu nombre."
        else:
            try:
                edad = int(edad_str)
                tarros = int(tarros_str)
            except ValueError:
                error = "Por favor, ingresa valores enteros válidos en edad y cantidad de tarros."
            else:
                if edad < 0:
                    error = "La edad no puede ser negativa."
                elif tarros < 1:
                    error = "La cantidad de tarros debe ser al menos 1."
                else:
                    total_sin_descuento, descuento, total_pagar = calcular_compra(
                        edad, tarros
                    )
                    resultado = {
                        "nombre": nombre,
                        "total_sin_descuento": total_sin_descuento,
                        "descuento": descuento,
                        "total_pagar": total_pagar,
                    }

        if error:
            valores = {"nombre": nombre, "edad": edad_str, "tarros": tarros_str}

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error,
        valores=valores,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    error = None
    valores = {"nombre": ""}

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        password = request.form.get("password", "")

        if not nombre or not password:
            error = "Por favor, ingresa tu nombre y contraseña."
            valores = {"nombre": nombre}
        else:
            mensaje = verificar_credenciales(nombre, password)

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        error=error,
        valores=valores,
    )


if __name__ == "__main__":
    app.run(debug=True)
