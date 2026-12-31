
from flask import Flask, render_template, request
from pathlib import Path

from eo import generate_images


BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    static_folder=str(BASE_DIR / "static"),
    static_url_path="/static"
)


@app.route("/", methods=["GET", "POST"])
def index():

    scene = None
    error = None

    if request.method == "POST":

        try:
            lat = float(request.form["latitude"])
            lon = float(request.form["longitude"])

            if not (-90 <= lat <= 90):
                raise ValueError("Invalid latitude.")

            if not (-180 <= lon <= 180):
                raise ValueError("Invalid longitude.")

            scene = generate_images(lat, lon)

        except Exception as e:

            error = str(e)
            print("ERROR:", error)

    return render_template(
        "index.html",
        scene=scene,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)