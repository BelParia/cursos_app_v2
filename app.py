from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for

from data import COURSES, OFFER, PRODUCTS

app = Flask(__name__)
app.config["SECRET_KEY"] = "cursosappv2-development"

reviews = []


@app.route("/")
def inicio():
    return render_template("inicio.html", courses=COURSES, offer=OFFER)


@app.route("/cursos")
def cursos():
    return render_template("cursos.html", courses=COURSES)


@app.route("/tienda")
def tienda():
    return render_template("tienda.html", products=PRODUCTS)


@app.route("/oferta")
def oferta():
    return render_template("oferta.html", offer=OFFER, courses=COURSES)


@app.route("/resenas", methods=["GET", "POST"])
def resenas():
    form_values = {"nombre": "", "comentario": ""}
    errors = {}

    if request.method == "POST":
        form_values = {
            "nombre": request.form.get("nombre", "").strip(),
            "comentario": request.form.get("comentario", "").strip(),
        }

        if not form_values["nombre"]:
            errors["nombre"] = "Escribe tu nombre para publicar la reseña."
        elif len(form_values["nombre"]) > 80:
            errors["nombre"] = "El nombre no puede superar los 80 caracteres."

        if not form_values["comentario"]:
            errors["comentario"] = "Cuéntanos qué te pareció el curso."
        elif len(form_values["comentario"]) > 500:
            errors["comentario"] = "El comentario no puede superar los 500 caracteres."

        if not errors:
            reviews.append(
                {
                    "nombre": form_values["nombre"],
                    "comentario": form_values["comentario"],
                    "fecha": datetime.now().strftime("%d/%m/%Y · %H:%M"),
                }
            )
            flash("Tu reseña ya forma parte del laboratorio.", "success")
            return redirect(url_for("resenas"))

        flash("Revisa los campos marcados antes de publicar.", "danger")

    return render_template(
        "resenas.html",
        reviews=list(reversed(reviews)),
        form_values=form_values,
        errors=errors,
    )


if __name__ == "__main__":
    app.run(debug=True)

