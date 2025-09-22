from flask import Flask
import webbrowser, threading

app = Flask(__name__)

# ---------- Common Navbar + Style ----------
navbar = """
    <div style='background:#d35400;padding:15px;text-align:center;'>
        <a href='/' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Home</a>
        <a href='/menu' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Menu</a>
        <a href='/services' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Services</a>
        <a href='/gallery' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Gallery</a>
        <a href='/book' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Book</a>
        <a href='/about' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>About</a>
        <a href='/contact' style='color:white;margin:10px;font-weight:bold;text-decoration:none;'>Contact</a>
    </div>
"""

style = """
    <style>
        body {
            font-family: Arial, sans-serif;
            margin:0;
            padding:0;
            background:#fdf2e9;
            color:#2c3e50;
            text-align:center;
        }
        h1 {
            color:#e67e22;
            margin-top:30px;
        }
        p { font-size:18px; }
        ul { list-style:none; padding:0; }
        li { font-size:18px; margin:8px; }
        img { border-radius:10px; margin:10px; }
        form { margin-top:20px; }
        input, button {
            padding:8px;
            margin:5px;
            border-radius:5px;
            border:1px solid #ccc;
        }
        button {
            background:#e67e22;
            color:white;
            font-weight:bold;
            border:none;
            cursor:pointer;
        }
        button:hover {
            background:#d35400;
        }
    </style>
"""

# ---------- Home ----------
@app.route("/")
def home():
    return style + navbar + """
        <h1>🍽️ Welcome to Amna's Restaurant</h1>
        <p>Delicious food, cozy atmosphere, and the best service in town!</p>
        <img src='https://source.unsplash.com/600x300/?restaurant' alt='Restaurant'>
    """

# ---------- Menu ----------
@app.route("/menu")
def menu():
    return style + navbar + """
        <h1>Our Menu 📖</h1>
        <ul>
            <li>🍗 Chicken Biryani - Rs. 350</li>
            <li>🥩 Beef Karahi - Rs. 800</li>
            <li>🍕 Pizza Margherita - Rs. 1200</li>
            <li>🍔 Cheese Burger - Rs. 450</li>
            <li>🥤 Cold Drink - Rs. 80</li>
        </ul>
    """

# ---------- Services ----------
@app.route("/services")
def services():
    return style + navbar + """
        <h1>Our Services 🛎️</h1>
        <ul>
            <li>Dine-In Experience</li>
            <li>Online Ordering & Delivery</li>
            <li>Outdoor Catering</li>
            <li>Private Parties & Events</li>
        </ul>
    """

# ---------- Gallery ----------
@app.route("/gallery")
def gallery():
    return style + navbar + """
        <h1>Food Gallery 🍕🍔🍛</h1>
        <img src='https://source.unsplash.com/200x200/?biryani'>
        <img src='https://source.unsplash.com/200x200/?pizza'>
        <img src='https://source.unsplash.com/200x200/?burger'>
        <img src='https://source.unsplash.com/200x200/?karahi'>
        <img src='https://source.unsplash.com/200x200/?dessert'>
    """

# ---------- Book a Table ----------
@app.route("/book")
def book():
    return style + navbar + """
        <h1>Book a Table 🪑🍽️</h1>
        <form>
            <input type='text' placeholder='Your Name'><br>
            <input type='number' placeholder='Number of Seats'><br>
            <input type='date'><br>
            <button type='submit'>Book Now</button>
        </form>
    """

# ---------- About ----------
@app.route("/about")
def about():
    return style + navbar + """
        <h1>About Us 💫</h1>
        <p>Amna's Restaurant was founded with love for food and people.</p>
        <p>We serve traditional Pakistani and continental dishes with a modern touch.</p>
    """

# ---------- Contact ----------
@app.route("/contact")
def contact():
    return style + navbar + """
        <h1>Contact Us 📞</h1>
        <p>📍 Location: Lahore, Pakistan</p>
        <p>📧 Email: info@amnasrestaurant.com</p>
        <p>📱 Phone: +92 300 1234567</p>
    """

# ---------- Auto Browser ----------
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=True)

