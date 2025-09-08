


from flask import Flask, render_template, request, redirect, url_for

try:
    from dicionario import cooperativas, texto_sobre
except ImportError:
    cooperativas = []
    texto_sobre = "Conteúdo não disponível."

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', cooperativas=cooperativas)

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        interesse = request.form.get('interesse')

        if nome and email:
            mensagem = f"Obrigado, {nome}! Seu cadastro foi recebido com sucesso. Aguarde o retorno de um dos nossos colaboradores!"
        else:
            mensagem = "Por favor, preencha todos os campos obrigatórios."

        return redirect(url_for('cadastro', mensagem=mensagem))

    mensagem = request.args.get('mensagem', '')
    return render_template('cadastro.html', mensagem=mensagem)

@app.route('/sobre')
def sobre():
    return render_template('sobre.html', texto=texto_sobre)

if __name__ == '__main__':
    app.run(debug=True)
