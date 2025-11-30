from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import io
import base64
import numpy as np

app = Flask(__name__)
"""Equação"""
def equacao_segundo_grau(a, b, c):
    delta = b**2 - 4 * a * c
    if a == 0:
        return "O valor de a não pode ser nulo!", None, None, None
    elif delta < 0:
        return f"Delta = {delta:.2f}. <br> Não há raizes reais." 
    elif delta == 0:
        x = -b / (2 * a)
        return f"Delta = {delta:.2f}.<br> Uma raiz: <br> x = {x:.2f}."
    else:
        x1 = (-b + delta**0.5) / (2 * a)
        x2 = (-b - delta**0.5) / (2 * a)
        return f"Delta = {delta:.2f}.<br> Raízes: <br> X1 = {x1:.2f}, <br> X2 = {x2:.2f}."
    
"""funções"""

def funcao_quadratica(a, b, c):

    if a == 0:
        return "O valor de a não pode ser nulo!", None, None, None

    delta = b**2 - 4*a*c
    xv = -b / (2*a)
    yv = -delta / (4*a)

    if delta < 0:
        texto = f"Delta = {delta:.2f}.<br>Não há raízes reais.<br>Vértice: Xv = {xv:.2f}, Yv = {yv:.2f}."
        return texto, delta, xv, yv

    elif delta == 0:
        x = xv
        texto = f"Delta = {delta:.2f}.<br>Uma raiz real: x = {x:.2f}.<br>Vértice: Xv = {xv:.2f}, Yv = {yv:.2f}."
        return texto, delta, xv, yv

    else:
        x1 = (-b + delta**0.5) / (2*a)
        x2 = (-b - delta**0.5) / (2*a)
        texto = (f"Delta = {delta:.2f}.<br>"
                 f"Raízes: X1 = {x1:.2f}, X2 = {x2:.2f}.<br>"
                 f"Vértice: Xv = {xv:.2f}, Yv = {yv:.2f}.")
        return texto, delta, xv, yv
                
def funcao_afim(a, b, x = None):
    if x is not None:
        f = a * x + b
        return f"O valor de F({x:.2f}), é de {f:.2f}"
    else:
        raiz = -(b/a)
        return f"Raiz da função, x = {raiz:.2f}"
            
def inequacao(a, b, c, sinal):
    delta = b ** 2 - 4 * a *c
    if a == 0:
        return f"O valor de a não pode ser nulo!"
    elif delta < 0:
        return "A Inequação não possui raizes reais."
    else:
        x1 = (-b + (delta**0.5)) / (2 * a)
        x2 = (-b - (delta**0.5)) / (2 * a)

        if x1 > x2:
            x1, x2 = x2, x1
            resultado = f"Raizes: <br> x1 = {x1:.2f},<br> x2 = {x2:.2f}"

            if a > 0:
                if sinal == ">":
                    resultado += f"<br>Solução: <br> x < {x1:.2f} ou x > {x2:.2f}"

                elif sinal == ">=":
                    resultado += f"<br>Solução:<br> x <= {x1:.2f} ou x >= {x2:.2f}"
                                    
                elif sinal == "<":
                    resultado += f"<br>Solução:<br> {x1:.2f} < x < {x2:.2f}"
                                    
                elif sinal == "<=":
                    resultado += f"<br>Solução:<br> {x1:.2f} <= x <= {x2:.2f}"
            else:
                if sinal == ">":
                    resultado += f"<br>Solução:<br> {x1:.2f} < x < {x2:.2f}"

                elif sinal == ">=":
                    resultado += f"<br>Solução:<br> {x1:.2f} <= x <= {x2:.2f}"

                elif sinal == "<":
                    resultado += f"<br>Solução:<br> x < {x1:.2f} ou x > {x2:.2f}"

                elif sinal == "<=":
                    resultado += f"<br>Solução:<br> x <= {x1:.2f} ou x >= {x2:.2f}"
    return resultado
                
def funcao_exponencial(a, b, x):
    if a == 0:
        return f"O valor de a não pode ser nulo!"
    elif a > 0 and a != 0:
        fe = a + (b ** x)
        return f"{fe:.2f}"
    else:
        return "O valor de 'a' deve ser positivo"

'''Juros abaixo'''

def juros_simples(c, i, t):
    j = c * i * t
    return f"Juros total {j:.2f}"

def juros_compostos(c, i, t):
    m = c * (1 + i) ** t
    return f"Juros total {m:.2f}"

'''Volumes abaixo'''

def volume_esfera(r):
    vol = 4/3 * 3.14 * r ** 3
    return f"O volume da Esfera é de {vol:.2f} L"

def volume_cubo(a):
    volc = a ** 3
    return f"O volume do Cubo é de {volc:.2f} L"

def volume_cilindro(r, h):
    volcl = 3.14 * r ** 2 *h
    return f"O volume do Cilindro é de {volcl:.2f} L"

def volume_piramide(ab, h):
    volp = 1/3 * ab * h
    return f"O volume da Piramide é de {volp:.2F} L"

def volume_prisma(ab, h):
    volpm = ab * h
    return f"O volume do Prisma é de {volpm:.2F} L"

'''Areas abaixo'''

def area_triangulo(b, h):
    ar = b * h / 2
    return f"A área do triangulo é de {ar:.2F}"

def area_quadrado(ld):
    arqd = ld ** 2
    return f"A área do quadrado é de {arqd:.2F}"

def area_retangulo(b, h):
    arrt = b * h
    return f"A área do retângulo é de {arrt:.2F}"

def area_losango(dm, dzin):
    arlg = (dm * dzin) / 2
    return f"A área do losango é de {arlg:.2F}"

def area_circulo(r):
    arcir = 3.14 * (r ** 2)
    return f"A área do circulo é de {arcir:.2F}"

#Pagina inicial

@app.route('/')
def homepage():
    return render_template("index.html")

@app.route('/equacao_segundo_grau.html', methods=["GET","POST"])
def esg():
    resultado = ''
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            c = float(request.form["c"])
            resultado = equacao_segundo_grau(a, b, c)
        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("equacao_segundo_grau.html", resultado=resultado)

#Função Quadratica

@app.route('/funcao_quadratica.html', methods=["GET","POST"])
def fq():
    resultado = ''
    imagem_png = None  

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            c = float(request.form["c"])

            resultado, delta, xv, yv = funcao_quadratica(a, b, c)
            
            x = np.linspace(-10, 10, 400)
            y = a*x*x + b*x + c

            fig, ax = plt.subplots(figsize=(6,6))

            ax.plot(x, y, color="yellowgreen", linewidth=2)

            ax.set_xticks(np.arange(-10, 11, 1))
            ax.set_yticks(np.arange(-10, 11, 1))
            ax.grid(True, which='both', linewidth=1, alpha=0.4)

            ax.spines['left'].set_position('center')
            ax.spines['bottom'].set_position('center')
            ax.spines['right'].set_color('none')
            ax.spines['top'].set_color('none')

            ax.set_xlim(-5, 5)
            ax.set_ylim(-5, 5)
            ax.set_aspect("equal")

            if xv is not None and yv is not None:
                ax.scatter(xv, yv, color="red")

            buffer = io.BytesIO()
            fig.savefig(buffer, format="png")
            buffer.seek(0)
            plt.close()

            imagem_png = base64.b64encode(buffer.getvalue()).decode("ascii")

        except ValueError:
            resultado = "Erro: todos os valores devem ser numéricos."

    return render_template("funcao_quadratica.html", resultado=resultado, grafico=imagem_png)


#Função Afim

@app.route('/funcao_afim.html', methods=["GET","POST"])
def fa():
    resultado = ''
    imagem_png = None

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            x_valor = request.form.get("x")

            if x_valor:
                x_valor = float(x_valor)
                resultado = funcao_afim(a, b, x_valor)
            else:
                resultado = funcao_afim(a, b)

            x = np.linspace(-10, 10, 400)
            y = a * x + b

            fig, ax = plt.subplots(figsize=(6,6))

            ax.plot(x, y, color="yellowgreen", linewidth=2)
        

            ax.spines["left"].set_position("center")
            ax.spines["bottom"].set_position("center")
            ax.spines["right"].set_color("none")
            ax.spines["top"].set_color("none")

            ax.set_xticks(np.arange(-10, 11, 1))
            ax.set_yticks(np.arange(-10, 11, 1))
            ax.grid(True, linewidth=1, alpha=0.3)

            ax.set_xlim(-5, 5)
            ax.set_ylim(-5, 5)
            ax.set_aspect("equal")

            if a != 0:
                raiz = -(b/a)
                ax.scatter(raiz, 0, color="red")

            buffer = io.BytesIO()
            fig.savefig(buffer, format="png")
            buffer.seek(0)
            plt.close()

            imagem_png = base64.b64encode(buffer.getvalue()).decode("ascii")

        except ValueError:
            resultado = "Erro: todos os valores devem ser numéricos."

    return render_template("funcao_afim.html", resultado=resultado, grafico=imagem_png)

#Inequação

@app.route('/inequacao.html', methods=["GET","POST"])
def ine():
    resultado = ''
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            c = float(request.form["c"])
            sinal = request.form["sinal"]
            resultado = inequacao(a, b, c, sinal)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("inequacao.html", resultado=resultado)

#Função Exponencial
@app.route('/funcao_exponencial.html', methods=["GET","POST"])
def fx():
    resultado = ''
    imagem_png = None

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            x_valor = request.form.get("x")

            if x_valor:
                x_valor = float(x_valor)
                resultado = funcao_exponencial(a, b, x_valor)
            else:
                resultado = funcao_exponencial(a, b)

            x = np.linspace(-5, 5, 400)
            y = a * (b ** x)

            fig, ax = plt.subplots(figsize=(6,4))

            ax.plot(x, y, color="#f26c23", linewidth=2)

            ax.spines["left"].set_position("zero")
            ax.spines["bottom"].set_position("zero")
            ax.spines["right"].set_color("none")
            ax.spines["top"].set_color("none")

            ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
            ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)

            ax.set_xticks(np.arange(-5, 6, 1))
            ax.set_yticks(np.arange(-5, 6, 1))

            ax.set_xlim(-5, 5)
            ax.set_ylim(-5, 5)

            ax.set_aspect("equal", adjustable="box")

            ax.grid(which='both', color='lightgray', linestyle='-', linewidth=0.8)

            buffer = io.BytesIO()
            fig.savefig(buffer, format="png", bbox_inches='tight')
            buffer.seek(0)
            plt.close()

            imagem_png = base64.b64encode(buffer.getvalue()).decode("ascii")

        except ValueError:
            resultado = "Erro: todos os valores devem ser numéricos."

    return render_template("funcao_exponencial.html",
                           resultado=resultado,
                           grafico=imagem_png)
#juros Simples
@app.route('/juros_simples.html', methods=["GET","POST"])
def js():
    resultado = ''
    if request.method == "POST":
        try:
            c = float(request.form["c"])
            i = float(request.form["i"])
            t = float(request.form["t"])
            resultado = juros_compostos(c, i, t)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("juros_simples.html", resultado=resultado)
#Juros Composto

@app.route('/juros_compostos.html', methods=["GET","POST"])
def jc():
    resultado = ''
    if request.method == "POST":
        try:
            c = float(request.form["c"])
            i = float(request.form["i"])
            t = float(request.form["t"])
            resultado = juros_compostos(c, i, t)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("juros_compostos.html", resultado=resultado)

#Volume da Esfera

@app.route('/volume_esfera.html', methods=["GET","POST"])
def ve():
    resultado = ''
    if request.method == "POST":
        try:
            r = float(request.form["r"])
            resultado = volume_esfera(r)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("volume_esfera.html", resultado=resultado)

#Volume do Cubo

@app.route('/volume_cubo.html', methods=["GET","POST"])
def vc():
    resultado = ''
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            resultado = volume_cubo(a)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("volume_cubo.html", resultado=resultado)

#Volume do Cilindro

@app.route('/volume_cilindro.html', methods=["GET","POST"])
def vcil():
    resultado = ''
    if request.method == "POST":
        try:
            r = float(request.form["r"])
            h = float(request.form["h"])
            resultado = volume_cilindro(r, h)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("volume_cilindro.html", resultado=resultado)

#Vomule piramide

@app.route('/volume_piramide.html', methods=["GET","POST"])
def vp():
    resultado = ''
    if request.method == "POST":
        try:
            ab = float(request.form["ab"])
            h = float(request.form["h"])
            resultado = volume_piramide(ab, h)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("volume_piramide.html", resultado=resultado)

#Volume do Prisma

@app.route('/volume_prisma.html', methods=["GET","POST"])
def vpri():
    resultado = ''
    if request.method == "POST":
        try:
            ab = float(request.form["ab"])
            h = float(request.form["h"])
            resultado = volume_prisma(ab, h)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("volume_prisma.html", resultado=resultado)

#Area do Triangulo

@app.route('/area_triangulo.html', methods=["GET","POST"])
def artriangulo():
    resultado = ''
    if request.method == "POST":
        try:
            b = float(request.form["b"])
            h = float(request.form["h"])
            resultado = area_triangulo(b, h)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("area_triangulo.html", resultado=resultado)
    
#Area Quadrado

@app.route('/area_quadrado.html', methods=["GET","POST"])
def arquadrado():
    resultado = ''
    if request.method == "POST":
        try:
            ld = float(request.form["ld"])
            resultado = area_quadrado(ld)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("area_quadrado.html", resultado=resultado)

@app.route('/area_retangulo.html', methods=["GET","POST"])
def arretang():
    resultado = ''
    if request.method == "POST":
        try:
            b = float(request.form["b"])
            h = float(request.form["h"])
            resultado = area_retangulo(b, h)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("area_retangulo.html", resultado=resultado)

@app.route('/area_losango.html', methods=["GET","POST"])
def arlosango():
    resultado = ''
    if request.method == "POST":
        try:
            dm = float(request.form["dm"])
            dzin = float(request.form["dzin"])
            resultado = area_losango(dm, dzin)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("area_losango.html", resultado=resultado)

@app.route('/area_circulo.html', methods=["GET","POST"])
def arcirc():
    resultado = ''
    if request.method == "POST":
        try:
            r = float(request.form["r"])
            resultado = area_circulo(r)

        except ValueError:
            resultado = "Erro: todos os valores devem ser númericos."
    return render_template("area_circulo.html", resultado=resultado)
    
if __name__ == "__main__":
    app.run(debug=True)