import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return '''<h1>Hello, World!</h1>
                <ul><li><strong>Master of Puppets</strong></li>
                    <li><strong>Enter Sandman</strong></li>
                    <li><strong>Fade to Black</strong></li>
                </ul>
                <a href="https://www.ticketbande.com/">Konser Bileti</a>'''
@app.route("/abc")
def abc():
    return '''<h1>Megadeth!</h1>
                <ul><li><strong>Tornado of Souls</strong></li>
                    <li><strong>Hangar 18</strong></li>
                    <li><strong>Public Enemy No:1</strong></li>
                    <li><strong>Symphony of Destruction</strong></li>
                    <li><strong>Holy Wars</strong></li>
                </ul>'''
@app.route("/yazitura")
def yazitura():
    sonuc = random.choice(["Yazı", "Tura"])
    return f"<h1>Sonuç: {sonuc}</h1>"


app.run(debug=True)
