from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_BOLETO = 12000

def calcular_total(compradores: int, boletos: int, cineco: bool) -> int:
    if compradores < 1:
        raise ValueError("La cantidad de compradores debe ser al menos 1.")
    if boletos < 1:
        raise ValueError("La cantidad de boletos debe ser al menos 1.")
    if boletos > compradores * 7:
        raise ValueError(f"No puedes comprar más de {compradores*7} boletos (7 por persona).")

    total = boletos * PRECIO_BOLETO

    # Descuento por cantidad de boletos
    if boletos > 5:
        total *= 0.85  # 15%
    elif 3 <= boletos <= 5:
        total *= 0.90  # 10%

    # Descuento adicional por tarjeta CINECO
    if cineco:
        total *= 0.90  # 10% adicional

    return round(total)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            nombre = request.form.get("nombre", "").strip()
            compradores = int(request.form.get("compradores", "0"))
            boletos = int(request.form.get("boletos", "0"))
            cineco = (request.form.get("cineco") == "si")

            total = calcular_total(compradores, boletos, cineco)
            resultado = {
                "nombre": nombre,
                "compradores": compradores,
                "boletos": boletos,
                "cineco": cineco,
                "total": total
            }
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Algo salió mal con los datos. Revisa los campos."

    return render_template("index.html", resultado=resultado, error=error)

if __name__ == "__main__":
    app.run(debug=True)