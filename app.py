# 1. Importar as classes necessárias do Flask
from flask import Flask, render_template, request

# 2. Criar uma instância da aplicação Flask
#    O Flask usa o nome do arquivo atual (__name__) para saber onde procurar recursos como a pasta 'templates'.
app = Flask(__name__)

# 3. Definir as rotas da aplicação

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/index')
def index():#funçao
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/faleconosco')
def faleconosco():
    return render_template('faleconosco.html')


# 4. Bloco para rodar a aplicação
if __name__ == '__main__':  # Corrigido: eram asteriscos duplos
    # app.run() inicia o servidor web.
    # debug=True ativa o modo de depuração, que reinicia o servidor automaticamente
    # a cada alteração no código e mostra mensagens de erro detalhadas no navegador.
    app.run(debug=True) 
    print("Servidor rodando na porta 5000")