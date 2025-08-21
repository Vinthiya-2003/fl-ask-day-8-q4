from flask import Flask, render_template, jsonify, flash, redirect, url_for, get_flashed_messages
import random

app = Flask(__name__)
app.secret_key = "secret123"   # needed for flash messages

# Dummy user count
user_count = 100

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/users/count")
def get_user_count():
    global user_count
    # simulate random new users joining
    user_count += random.choice([0, 1])
    return jsonify({"count": user_count})

if __name__ == "__main__":
    app.run(debug=True)
