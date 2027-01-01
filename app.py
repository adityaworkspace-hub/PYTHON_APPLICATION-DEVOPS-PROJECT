from pathlib import Path
from flask import Flask, render_template, request

app = Flask(__name__)

MODELS = [
    {"slug": "m4", "name": "M4 Coupé", "type": "performance", "hue": 215,
     "line": "A two-door built for the driver who takes the long way home."},
    {"slug": "m3", "name": "M3 Sedan", "type": "performance", "hue": 355,
     "line": "Track temperament with four doors and room for the weekend."},
    {"slug": "i7", "name": "i7", "type": "electric", "hue": 190,
     "line": "The flagship saloon, moving in near silence."},
    {"slug": "ix3", "name": "iX3", "type": "electric", "hue": 165,
     "line": "An electric SUV from the Neue Klasse generation."},
    {"slug": "x5", "name": "X5", "type": "suv", "hue": 35,
     "line": "Space, height and composure for any road."},
]

@app.context_processor
def image_helper():
    def image_for(slug):
        path = Path(app.static_folder) / "images" / f"{slug}.jpg"
        return f"images/{slug}.jpg" if path.exists() else None
    return {"image_for": image_for}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/models")
def models():
    return render_template("models.html", models=MODELS)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/experience")
def experience():
    return render_template("experience.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    name = request.form.get("name", "").strip() if request.method == "POST" else ""
    return render_template("contact.html", name=name, models=MODELS)

if __name__ == "__main__":
    app.run(debug=True)
