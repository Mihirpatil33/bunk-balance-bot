from flask import Flask, render_template, request
from erp_bot.erp_scraper import get_attendance
from erp_bot.bunk_calculator import calculate_bunk

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        data = get_attendance(username, password)
        result = calculate_bunk(data)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
