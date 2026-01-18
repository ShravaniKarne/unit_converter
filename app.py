from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def converter():
    result = ""
    if request.method == "POST":
        value = float(request.form["value"])
        conversion = request.form["conversion"]

        if conversion == "c_to_f":
            result = f"{value} °C = {(value * 9/5) + 32} °F"
        elif conversion == "km_to_miles":
            result = f"{value} KM = {value * 0.621371} Miles"
        elif conversion == "kg_to_pounds":
            result = f"{value} KG = {value * 2.20462} Pounds"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)
