from flask import Flask, request

app = Flask(__name__)
app.config["DEBUG"] = True


@app.route("/")
@app.route("/home")
@app.route("/index")
def home():
    return "Hello students!"


@app.route(rule="/user/<username>")
def profile(username) -> str:
    return f"Hello {username}"


@app.route("/<int:year>/<int:month>/<title>")
def article(year, month, title):
    return f"{year}/{month}/{title}/{request.args["name"]}"


books: dict = {}


@app.route("/book", methods=["POST", "DELETE"])
def book():
    my_json = request.get_json()
    id = my_json["id"]

    if request.method == "POST":
        book = my_json["book"]
        books[id] = book

    elif request.method == "DELETE":
        if id in books:
            del books[id]
    return books


if __name__ == "__main__":
    app.run()
