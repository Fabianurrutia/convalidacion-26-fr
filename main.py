from flask import Flask, render_template, request

app = Flask(__name__)

# Constants
PRICE_PER_BOTTLE = 9000

USERS = {
    "juan": ("admin", "Administrador"),
    "pepe": ("user", "Usuario"),
}

MESSAGES = {
    "welcome": "Bienvenido {rol} {name}",
    "error": "Usuario o contraseña incorrectos",
}

# Functions
def get_discount(age):
    if 18 <= age <= 30:
        return 0.15
    elif age > 30:
        return 0.25
    return 0.0


def calculate_purchase(age, quantity):
    total_without_discount = quantity * PRICE_PER_BOTTLE
    discount = total_without_discount * get_discount(age)
    total_to_pay = total_without_discount - discount
    return total_without_discount, discount, total_to_pay


def validate_user(name, password):
    name = name.strip().lower()
    if name in USERS and USERS[name][0] == password:
        rol = USERS[name][1]
        return MESSAGES["welcome"].format(name=name, rol=rol)
    return MESSAGES["error"]

# Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def exercise_one():
    result = None

    if request.method == "POST":
        name = request.form["name"]
        age = int(request.form["age"])
        quantity = int(request.form["quantity"])

        total_without_discount, discount, total_to_pay = calculate_purchase(age, quantity)

        result = {
            "name": name,
            "total_without_discount": total_without_discount,
            "discount": discount,
            "total_to_pay": total_to_pay,
        }

    return render_template("exercises/exercise1.html", result=result)

@app.route("/ejercicio2", methods=["GET", "POST"])
def exercise_two():
    message = None

    if request.method == "POST":
        name = request.form["name"]
        password = request.form["password"]
        message = validate_user(name, password)

    return render_template("exercises/exercise2.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
