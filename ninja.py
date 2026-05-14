from flask import Flask, render_template, request, session, redirect
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = "ninja_secret_key"

LOCATIONS = {
    "farm":   {"label": "Farm",   "emoji": "🌾", "min": 10, "max": 20},
    "cave":   {"label": "Cave",   "emoji": "⛏️",  "min": 5,  "max": 10},
    "house":  {"label": "House",  "emoji": "🏠", "min": 2,  "max": 5},
    "casino": {"label": "Casino", "emoji": "🎰", "min": -50, "max": 50},
}

WIN_TARGET = 500
MAX_MOVES  = 15

@app.route("/")
def index():
    if "gold" not in session:
        session["gold"]       = 0
        session["moves"]      = 0
        session["activities"] = []
        session["game_over"]  = None
    return render_template("index.html",
                           gold=session["gold"],
                           moves=session["moves"],
                           activities=session["activities"],
                           game_over=session["game_over"],
                           win_target=WIN_TARGET,
                           max_moves=MAX_MOVES,
                           locations=LOCATIONS)

@app.route("/process_money", methods=["POST"])
def process_money():
    if session.get("game_over"):
        return redirect("/")

    building = request.form.get("building")
    if building not in LOCATIONS:
        return redirect("/")

    loc    = LOCATIONS[building]
    amount = random.randint(loc["min"], loc["max"])

    # Casino can earn OR lose
    if building == "casino":
        amount = random.randint(0, 50) * random.choice([1, -1])

    session["gold"]  = max(0, session["gold"] + amount)
    session["moves"] = session["moves"] + 1

    now     = datetime.now().strftime("%Y/%m/%d %I:%M %p")
    label   = loc["label"].lower()
    emoji   = loc["emoji"]

    if building == "casino":
        if amount >= 0:
            msg  = f"{emoji} Won {amount} golds at the casino! Lucky! ({now})"
            kind = "gain"
        else:
            msg  = f"{emoji} Entered a casino and lost {abs(amount)} golds... Ouch.. ({now})"
            kind = "loss"
    else:
        msg  = f"{emoji} Earned {amount} golds from the {label}! ({now})"
        kind = "gain"

    # Prepend so most-recent is first
    session["activities"] = [{"msg": msg, "kind": kind}] + session["activities"]

    if session["gold"] >= WIN_TARGET:
        session["game_over"] = "win"
    elif session["moves"] >= MAX_MOVES:
        session["game_over"] = "lose"

    # Required for mutable session objects (lists/dicts)
    session.modified = True
    return redirect("/")

@app.route("/reset")
def reset():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True,port=5001)