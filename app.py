

from flask import Flask, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

balance = 10000.00
trades = [].

HTML = """
<!DOCTYPE html>
<html lang="ht">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Trader Haiti</title>
<style>
body {
    margin:0;
    background:#101827;
    color:white;
    font-family:Arial,sans-serif;
}
header {
    background:#07111f;
    padding:22px;
    text-align:center;
    border-bottom:2px solid #16c784;
}
h1 {color:#16c784;}
.container {
    padding:18px;
    max-width:650px;
    margin:auto;
}
.card {
    background:#1c293b;
    padding:18px;
    border-radius:12px;
    margin:15px 0;
}
.balance {
    font-size:30px;
    color:#16c784;
}
select,input,button {
    width:100%;
    padding:13px;
    margin:8px 0;
    border-radius:7px;
    border:none;
    box-sizing:border-box;
}
button {
    background:#16c784;
    color:#07111f;
    font-weight:bold;
    font-size:16px;
}
.sell {background:#ea3943;color:white;}
.small {color:#aab7c5;font-size:13px;}
</style>
</head>
<body>

<header>
<h1>🇭🇹 AI TRADER HAITI</h1>
<p>Forex & Crypto Trading Platform</p>
</header>

<div class="container">

<div class="card">
<h3>Kont Demo</h3>
<div class="balance">$ {{ balance }}</div>
<p>Kapital pou teste sèlman</p>
<p class="small">Mode: DEMO - Pa gen lajan reyèl</p>
</div>

<div class="card">
<h3>Chwazi mache</h3>
<form method="POST" action="/trade">

<label>Mache</label>
<select name="market">
<option>Forex - EUR/USD</option>
<option>Forex - GBP/USD</option>
<option>Forex - USD/JPY</option>
<option>Crypto - BTC/USDT</option>
<option>Crypto - ETH/USDT</option>
</select>

<label>Montan pou teste ($)</label>
<input type="number" name="amount"
min="1" max="10000" step="1"
value="100" required>

<label>Direksyon</label>
<select name="action">
<option value="BUY">BUY (Achte)</option>
<option value="SELL">SELL (Vann)</option>
</select>

<button type="submit">Lanse tès tranzaksyon</button>
</form>
</div>

<div class="card">
<h3>Aktivite AI Trader</h3>
<p>Forex: Disponib pou tès</p>
<p>Crypto: Disponib pou tès</p>
<p>Otomatik reyèl: Pa aktive</p>
<p class="small">
Sistèm sa a poko resevwa done mache an dirèk.
</p>
</div>

<div class="card">
<h3>Istorik tranzaksyon Demo</h3>
{% if trades %}
{% for t in trades %}
<p>
{{ t.time }}<br>
{{ t.market }} - {{ t.action }}<br>
Montan: ${{ t.amount }}
</p>
<hr>
{% endfor %}
{% else %}
<p>Pa gen tranzaksyon pou kounye a.</p>
{% endif %}
</div>

</div>
</body>
</html>
"""

@app.route("/")
def home():
    return HTML_PAGE()

def HTML_PAGE():
    from flask import render_template_string
    return render_template_string(
        HTML,
        balance=round(balance, 2),
        trades=trades
    )

@app.route("/trade", methods=["POST"])
def trade():
    global balance

    market = request.form.get("market")
    action = request.form.get("action")

    try:
        amount = float(request.form.get("amount", 0))
    except (ValueError, TypeError):
        return "Montan pa valid", 400

    if amount <= 0 or amount > balance:
        return "Montan pa valid oswa balans ensifizan", 400
        

    if action not in ["BUY", "SELL"]:
        return "Direksyon pa valid", 400

    balance -= amount

    trades.insert(0, {
        "market": market,
        "action": action,
        "amount": round(amount, 2),
        "time": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port= int(__import__("os").environ.get("PORT", 10000))
    )
# Mise a jour AI Trader Haiti
