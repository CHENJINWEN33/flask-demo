from flask import Flask
import redis



app = Flask(__name__)
r = redis.Redis(host="redis", port=6379)


@app.route("/")
def home():
    count = r.incr("visits")
    return f"Hello Docker! 你是第{count}位访客\n"

@app.route("/ping")
def ping():
    return {"status": "ok"}

@app.route("/mtr")
def mtr():
    return {"speed": "stable"}
