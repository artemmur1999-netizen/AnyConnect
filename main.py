from flask import Flask

app = Flask(__name__)

usertc = []

@app.route("/")
def main():
    with open("index.html", "r") as f:
        s = f.read()
    return s

@app.route("/<idp>/<ip>")
def connect(idp, id):
    usertc.append({"idp": idp, "c": True, "ip": ip, "con": False})
    return "ok"

@app.route("/<ip>/iscon")
def c(ip):
    for i in usertc:
        ipc = i["ip"]
        if ip == ipc:
            #изменение с на False
            return True
        else:
            return False
    return None

@app.route("/<ip>/connect")
def 

app.run(port=10000, host="0.0.0.0", debug=False)
