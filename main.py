
from flask import Flask, render_template, abort, request

app = Flask(__name__)

# Opções de tamanho
SIZES = {
    1: {"name": "Pequena", "price": 25},
    2: {"name": "Média", "price": 35},
    3: {"name": "Grande", "price": 45},
}

# Opções de massa
DOUGHS = {
    1: {"name": "Tradicional", "price": 0},
    2: {"name": "Borda recheada", "price": 8}
}

# Opções de ingredientes
TOPPINGS = {
    1: {"name": "Calabresa", "price": 4},
    2: {"name": "Champignon", "price": 3},
    3: {"name": "Azeitona", "price": 2},
    4: {"name": "Queijo extra", "price": 5}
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

# Cria uma rota que aceita requisições GET e POST
@app.route("/contato", methods=["GET", "POST"])
def contato():

    # Verifica se o usuário enviou o formulário
    if request.method == "POST":

        # Recupera os dados enviados pelo formulário HTML
        # Dica: esses nomes precisam corresponder aos atributos name dos campos
        nome = request.form["nome"]
        email = request.form["email"]
        mensagem = request.form["mensagem"]

        # Exibe uma página de confirmação
        # Enviamos os dados recebidos para o template HTML
        return render_template(
            "formulario_enviado.html",
            nome=nome,
            email=email,
            mensagem=mensagem
        )

    # Se a requisição não for POST, apresenta o formulário
    # Explore: qual método HTTP é utilizado quando acessamos uma página normalmente?
    return render_template("contato.html")

if __name__ == "__main__":
    app.run(debug=True)
