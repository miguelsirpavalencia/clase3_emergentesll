from flask import Flask

app = Flask(__name__)


@app.route("/usuario/<nombre>")
def perfil_usuario(nombre):
    return f'<p>Perfil: <strong>{nombre}</strong></p>'


@app.route("/post/<id>")
def ver_post(id):
    return f'Mostrando el post: <strong>{id}</strong>'

@app.route("/categoria/<categoria>/<producto>")
def productos(categoria,producto):
    return f'Categoria:<strong>{categoria}</strong> Producto: <strong>{producto}</strong>'

if __name__ == "__main__":
    app.run(debug=True)