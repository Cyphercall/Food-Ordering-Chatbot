from flask import Flask, render_template, request, jsonify, session
import sqlite3, os, re
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this")
DB = os.path.join(os.path.dirname(__file__), "orders.db")
MENU = [
 {"id":1,"name":"Margherita Pizza","price":249,"keywords":["pizza","margherita"]},
 {"id":2,"name":"Veg Burger","price":149,"keywords":["burger"]},
 {"id":3,"name":"Paneer Wrap","price":179,"keywords":["wrap","paneer"]},
 {"id":4,"name":"French Fries","price":99,"keywords":["fries","potato"]},
 {"id":5,"name":"Cold Coffee","price":119,"keywords":["coffee","cold coffee"]},
 {"id":6,"name":"Chocolate Brownie","price":129,"keywords":["brownie","dessert"]}
]
def conn():
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init_db():
 with conn() as c:
  c.execute("""CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY AUTOINCREMENT, customer TEXT, items TEXT, total REAL, payment_method TEXT, payment_status TEXT, created_at TEXT)""")
def cart():
 return session.setdefault("cart", {})
def cart_details():
 result=[]
 for item in MENU:
  qty=int(cart().get(str(item["id"]),0))
  if qty: result.append({**item,"quantity":qty,"subtotal":qty*item["price"]})
 return result
def total():
 return sum(x["subtotal"] for x in cart_details())
@app.route("/")
def index(): return render_template("index.html", menu=MENU)
@app.route("/api/menu")
def menu(): return jsonify(MENU)
@app.route("/api/chat",methods=["POST"])
def chat():
 msg=(request.json or {}).get("message","").lower().strip()
 if not msg: return jsonify({"reply":"Please type an item or ask to see the menu."})
 if any(x in msg for x in ["menu","what do you have","show food"]):
  return jsonify({"reply":"Today's menu: "+", ".join(f'{x["name"]} (₹{x["price"]})' for x in MENU)+". Type an item name to add it."})
 if "clear cart" in msg or "remove all" in msg:
  session["cart"]={}; return jsonify({"reply":"Your cart is now empty."})
 if "checkout" in msg or "total" in msg or "cart" == msg:
  return jsonify({"reply":f"Your cart total is ₹{total()}. Use the cart panel to review and checkout."})
 match=None
 for item in MENU:
  if any(k in msg for k in item["keywords"]) or item["name"].lower() in msg:
   match=item; break
 if match:
  qty_match=re.search(r"\b(\d+)\b",msg); qty=max(1,min(20,int(qty_match.group(1)))) if qty_match else 1
  c=cart(); c[str(match["id"])]=int(c.get(str(match["id"]),0))+qty; session["cart"]=c
  return jsonify({"reply":f"Added {qty} × {match['name']} to your cart. Your current total is ₹{total()}."})
 return jsonify({"reply":"I couldn't match that to a menu item. Try 'show menu', 'add 2 burgers', or 'checkout'."})
@app.route("/api/cart")
def get_cart(): return jsonify({"items":cart_details(),"total":total()})
@app.route("/api/cart/update",methods=["POST"])
def update_cart():
 data=request.json or {}; iid=str(data.get("id")); qty=max(0,min(20,int(data.get("quantity",0))))
 if iid not in [str(x["id"]) for x in MENU]: return jsonify({"error":"Invalid item"}),400
 c=cart()
 if qty: c[iid]=qty
 else: c.pop(iid,None)
 session["cart"]=c
 return jsonify({"items":cart_details(),"total":total()})
@app.route("/api/checkout",methods=["POST"])
def checkout():
 data=request.json or {}; customer=(data.get("customer") or "Guest").strip()[:80]
 payment=data.get("payment_method","demo")
 items=cart_details()
 if not items: return jsonify({"error":"Your cart is empty."}),400
 # Demo-only checkout: no real payment is collected or processed.
 status="DEMO - NOT CHARGED"
 with conn() as c:
  cur=c.execute("INSERT INTO orders(customer,items,total,payment_method,payment_status,created_at) VALUES(?,?,?,?,?,?)",
   (customer, ", ".join(f'{x["quantity"]}x {x["name"]}' for x in items), total(), payment, status, datetime.now().isoformat(timespec="seconds")))
  oid=cur.lastrowid
 session["cart"]={}
 return jsonify({"message":f"Demo order #{oid} placed. No payment was collected.","order_id":oid})
@app.route("/api/orders")
def orders():
 with conn() as c: rows=c.execute("SELECT * FROM orders ORDER BY id DESC LIMIT 20").fetchall()
 return jsonify([dict(r) for r in rows])
if __name__=="__main__":
 init_db(); app.run(debug=True)
