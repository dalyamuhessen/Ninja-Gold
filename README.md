# ⚔️ Ninja Gold

A Flask mini-game where a ninja earns (or loses) gold by visiting different locations. Built to practice Flask sessions, POST forms, and hidden inputs.

---

## 🎮 Gameplay

- You start with **0 gold**
- Visit locations to earn gold each turn
- Goal: reach **500 gold** in **15 moves or fewer**
- The Casino can earn **or** lose you gold — gamble wisely!

| Location | Earnings        |
|----------|-----------------|
| 🌾 Farm  | +10 to +20 gold |
| ⛏️ Cave  | +5 to +10 gold  |
| 🏠 House | +2 to +5 gold   |
| 🎰 Casino| -50 to +50 gold |

---

## 🧠 Key Concepts Practiced

- **Flask sessions** — gold total and activity log persist across requests
- **Hidden form inputs** — each location form passes its name via `<input type="hidden">`
- **POST → Redirect → GET** pattern — prevents form resubmission on refresh
- **Jinja2 templating** — dynamic rendering of gold, moves, and log entries
- **No if/elif chain** — all four locations are handled via a single `LOCATIONS` dictionary lookup

---

## ✅ Features

- [x] Four location forms with correct gold ranges
- [x] Session-based gold and move tracking
- [x] Activity log (newest entry first)
- [x] Color-coded log (green = gain, red = loss)
- [x] Win condition: 500 gold in ≤ 15 moves
- [x] Lose condition: 15 moves without reaching 500 gold
- [x] Reset button (mid-game and after game over)
- [x] Progress bar toward gold goal

---

## 🐛 Troubleshooting

**Port access error on Windows:**
```
An attempt was made to access a socket in a way forbidden by its access permissions
```
→ Port 5000 is reserved by Windows/Hyper-V. The app is set to port 5001. If 5001 is also blocked, change the port in the last line of `ninja.py`:
```python
app.run(debug=True, port=8000)
```

**Template not found:**
Make sure your folder structure matches exactly — `templates/` must be inside the same directory as `ninja.py`.

**Session not saving between requests:**
Make sure `app.secret_key` is set in `ninja.py`. It is required for Flask sessions to work.
