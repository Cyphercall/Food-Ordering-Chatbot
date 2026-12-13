# 🍔 Food Ordering Chatbot

An NLP-powered food ordering chatbot designed to simplify restaurant ordering through conversational interactions.

The application allows customers to explore the restaurant menu, add food items to their cart, manage quantities, calculate order totals, and place demo orders. Customer order information is stored in an SQLite database for future reference.

## ✨ Features

- 💬 Interactive food ordering chatbot.
- 🍕 Restaurant menu browsing.
- 🛒 Add items to cart through chatbot or menu buttons.
- 🔢 Update item quantities.
- 💰 Automatic cart total calculation.
- 🧾 Demo checkout functionality.
- 💾 SQLite database integration.
- 📋 Customer order history.
- 🎨 Responsive restaurant ordering interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| NLP | Understanding customer orders |
| SQLite | Order storage |
| HTML | Frontend structure |
| CSS | User interface design |
| JavaScript | Interactive functionality |


## 📂 Project Structure

```text
food-ordering-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── orders.db
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── app.js
```
##📊 Dashboard Preview

![Food Ordering Chatbot](Screenshot/focscreenshot1.png)

![Food Ordering Chatbot](Screenshot/focscrennshot2.png)



## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Cyphercall/Food-Ordering-Chatbot
```

### 2. Open the Project

Open the project folder in Visual Studio Code.

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 💡 How It Works

1. Customers interact with the chatbot.
2. The chatbot identifies the requested food item using keyword-based NLP.
3. The selected food item is added to the shopping cart.
4. Customers can increase or decrease item quantities.
5. The application calculates the total order amount.
6. Customers enter their name and place a demo order.
7. Order information is stored in the SQLite database.

## 💬 Example Chatbot Commands

```text
Show menu

Add 2 burgers

Add paneer wrap

Checkout

Clear cart
```

## 💳 Payment Information

The current version includes a simulated checkout process. It does not collect payments or connect to a real payment gateway.

Future versions can integrate secure payment providers such as Razorpay or Stripe.

## 🚀 Future Enhancements

- Real payment gateway integration.
- Customer registration and login.
- Restaurant admin dashboard.
- Order status tracking.
- Improved NLP-based order understanding.
- Email and SMS order notifications.

## 👨‍💻 Author

Raman Zanwar



---

⭐ If you like this project, don't forget to star the repository!
