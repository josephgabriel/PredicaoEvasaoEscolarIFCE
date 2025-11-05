from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# carregar o modelo de machine learning
with open("modelo.pkl", "rb") as f:
    modelo = pickle.load(f)

@app.route('/')
def index():
    return render_template('index.html')

def prever():
    #coletar dados
    idade = int(request.form['idade'])
    faltas = int(request.form['faltas'])
    nota_media = float(request.form['nota_media'])

    #criar um array para o modelo
    dados = np.array([[idade, faltas, nota_media]])

    #previsao
    previsao = modelo.predict(dados)[0]

    #intepretar resultado
    if previsao == 1:
        resultado = "Risco de evasão"
    else:
        resultado = "Risco de evasão baixo"

    return render_template('resultado.html', resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)