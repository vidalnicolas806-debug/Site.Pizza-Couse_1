
from flask import Flask, render_template, abort

app = Flask(__name__)

# Opções de tamanho
SIZES = {
    1: {"name": "Mini", "price": 10},
    2: {"name": "Pequena", "price": 25},
    3: {"name": "Média", "price": 35},
    4: {"name": "Grande", "price": 45},
    5: {"name": "Gigante", "price": 65}
}

# Opções de massa
DOUGHS = {
    1: {"name": "Tradicional", "price": 0},
    2: {"name": "Borda recheada", "price": 8},
    3: {"name": "À moda do chef", "price": 7}
}

# Opções de ingredientes
TOPPINGS = {
    1: {"name": "Calabresa", "price": 7},
    2: {"name": "Champignon", "price": 5},
    3: {"name": "Azeitona", "price": 2},
    4: {"name": "Queijo", "price": 5},
    5: {"name": "Bacon", "price": 6},
    6: {"name": "Nada", "price": 0}
}


# Página inicial
@app.route("/")
def index():
    return render_template("index.html", sizes=SIZES)


# Escolha da massa
@app.route("/<int:size>")
def dough(size):

    if size not in SIZES:
        abort(404)

    return render_template(
        "dough.html",
        size=size,
        pizza=SIZES[size],
        doughs=DOUGHS
    )


# Escolha dos ingredientes
@app.route("/<int:size>/<int:dough_id>")
def toppings(size, dough_id):

    if size not in SIZES or dough_id not in DOUGHS:
        abort(404)

    return render_template(
        "toppings.html",
        size=size,
        dough_id=dough_id,
        pizza=SIZES[size],
        dough=DOUGHS[dough_id],
        toppings=TOPPINGS
    )


# Resultado final
@app.route("/<int:size>/<int:dough_id>/<int:topping_id>")
def end(size, dough_id, topping_id):

    if (size not in SIZES or
        dough_id not in DOUGHS or
        topping_id not in TOPPINGS):
        abort(404)

    pizza = SIZES[size]
    dough = DOUGHS[dough_id]
    topping = TOPPINGS[topping_id]

    # Calculando o preço
    total = pizza["price"] + dough["price"] + topping["price"]

    return render_template(
        "end.html",
        pizza=pizza,
        dough=dough,
        topping=topping,
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True)
