from flask import Flask, render_template

app = Flask(__name__)

# Read attack logs
def get_attack_logs():
    try:
        with open("../logs/attack_logs.txt", "r") as f:
            return f.readlines()
    except FileNotFoundError:
        return ["No attacks detected yet."]

@app.route("/")
def dashboard():
    logs = get_attack_logs()
    return render_template("index.html", logs=logs)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
