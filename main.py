from flask import Flask
import random
from function import *
app = Flask(__name__)

@app.route("/")
def header():
    return """
        <link rel="stylesheet" href="static/style.css">

        <nav>
            <a href="/">Ana sayfa</a>
            <a href="/rastgele_gercek">Rastgele bir gerçeği görüntüle</a>
            <a href="/yazi_tura">Yazı tura at</a>
            <a href="/rastgele_renk">Rastgele renk oluştur</a>
        </nav>

        <h1>Websitem'e hoş geldiniz!</h1>
        <img src="https://th.bing.com/th/id/R.5e78affab2547d678e4c5458dd931381?rik=nDNZybR9CbnmdQ&pid=ImgRaw&r=0" alt="Image1">

    """

@app.route("/rastgele_gercek")
def rastgele_gercek_route():
    return f"""
        <link rel="stylesheet" href="static/style.css">

        <nav>
            <a href="/">Ana sayfa</a>
            <a href="/rastgele_gercek">Rastgele bir gerçeği görüntüle</a>
            <a href="/yazi_tura">Yazı tura at</a>
            <a href="/rastgele_renk">Rastgele renk oluştur</a>
        </nav>

        <h1>Rastgele Gerçek</h1>
        <p>{random_fact()}</p>
        <a href="/">Geri dön ↩</a>
    """

@app.route("/yazi_tura")
def yazi_tura_route():
    return f"""
        <link rel="stylesheet" href="static/style.css">

        <nav>
            <a href="/">Ana sayfa</a>
            <a href="/rastgele_gercek">Rastgele bir gerçeği görüntüle</a>
            <a href="/yazi_tura">Yazı tura at</a>
            <a href="/rastgele_renk">Rastgele renk oluştur</a>
        </nav>

        <h1>Yazı Tura</h1>
        <p>Sonuç: {yazitura()}</p>
        <a href="/">Geri dön ↩</a>
    """

@app.route("/rastgele_renk")
def random_color_route():
    return f"""
        <link rel="stylesheet" href="static/style.css">

        <nav>
            <a href="/">Ana sayfa</a>
            <a href="/rastgele_gercek">Rastgele bir gerçeği görüntüle</a>
            <a href="/yazi_tura">Yazı tura at</a>
            <a href="/rastgele_renk">Rastgele renk oluştur</a>
        </nav>

        <body style="background-color:{random_color()}; color:white;">
            <h1>Rastgele Renk Üretici</h1>
            <h2>Renk Kodu: {random_color()}</h2>
            <a href="/">Geri dön ↩</a>
        </body>
    """

if __name__ == "__main__":
    app.run(debug=True)