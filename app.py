from flask import Flask, render_template, request
import random

app = Flask(__name__)

bosanci = [
    {
        "image": "bosanac1.png",
        "opis": "Vozi Golf 2 bez haube i tvrdi da manje troši."
    },
    {
        "image": "bosanac2.png",
        "opis": "Pije kafu 5 sati i priča kako je nekad burek bio 1 marku."
    },
    {
        "image": "bosanac3.png",
        "opis": "Popravlja televizor udarcem daljinskog."
    },
    {
        "image": "bosanac4.png",
        "opis": "Ima 3 jakne ali svaka miriše na roštilj."
    },
    {
        "image": "bosanac5.png",
        "opis": "Kaže 'samo da nešto pojedemo' i naruči za 6 osoba."
    }
]

@app.route("/", methods=["GET", "POST"])
def index():

    rezultat = None

    if request.method == "POST":

        ime = request.form.get("ime")
        datum = request.form.get("datum")

        izbor = random.choice(bosanci)

        rezultat = {
            "ime": ime,
            "datum": datum,
            "opis": izbor["opis"],
            "image": izbor["image"]
        }

    return render_template("index.html", rezultat=rezultat)


if __name__ == "__main__":
    app.run(debug=True)