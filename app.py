from flask import request
from pymongo import MongoClient
import json
from flask import Flask, jsonify, render_template

app = Flask(__name__)
items = MongoClient("mongodb://localhost:27017")["todo_db"]["items"]

@app.route("/submittodoitem", methods=["POST"])
def submit():
    items.insert_one({"itemName": request.form["itemName"],
                      "itemDescription": request.form["itemDescription"]})
    return "Item saved"

@app.route("/api")
def api():
    with open("data.json") as f:
        return jsonify(json.load(f))

@app.route("/todo")
def todo():
    return render_template("todo.html")

if __name__ == "__main__":
    app.run(debug=True)
