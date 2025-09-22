from flask import Flask
import webbrowser, threading

app = Flask(__name__)

# ---------- Style + Navbar (common for all pages) ----------
style = """
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            padding: 0;
            background: #fdf2e9;
            text-align: center;
        }
        .navbar {
            background: #e67e22;
            padding: 15px;
        }
        .navbar a {
            color: white;
            margin: 10px;
            font-weight: bold;
            text-decoration: none;
        }
        .navbar a:hover {
            color: yellow;
        }
        h1 {
            color: #d35400;
            margin-top: 20px;
        }
        p, li {
            font-size: 18px;
        }
        button {
            background: #e67e22;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            margin-top: 10px;
        }
        button:hover {
            background: #d35400;
        }
        img {
            border-radius: 10px;
            margin: 10px;
            box-shadow: 0px 2px 6px gray;
        }
        .container {
            padding: 20px;
        }
    </style>
"""

navbar = """
    <div class="navbar">
        <a href="/">Home</a>
        <a href="/menu">Menu</a>
        <a href="/services">Services</a>
        <a href="/gallery">Gallery</a>
        <a href="/book">Book</a>
        <a href="/about">About</a>
        <a href="/contact">Contact</a>
    </div>
"""

# ---------- Home ----------
@app.route("/")
def home():
    return style + navbar + """
        <div class="container">
            <h1>🍽️ Welcome to Amna's Restaurant</h1>
            <p>Delicious food, cozy atmosphere, and the best service in town!</p>
            <img src="https://source.unsplash.com/600x300/?restaurant" alt="Restaurant">
        </div>
    """

# ---------- Menu ----------
@app.route("/menu")
def menu():
    return style + navbar + """
        <div class="container">
            <h1>📖 Our Menu</h1>
            <ul>
                <li>🍗 Chicken Biryani - Rs. 350</li>
                <li>🥩 Beef Karahi - Rs. 800</li>
                <li>🍕 Pizza Margherita - Rs. 1200</li>
                <li>🍔 Cheese Burger - Rs. 450</li>
                <li>🥤 Cold Drink - Rs. 80</li>
            </ul>
        </div>
    """

# ---------- Services ----------
@app.route("/services")
def services():
    return style + navbar + """
        <div class="container">
            <h1>🛎️ Our Services</h1>
            <ul>
                <li>Dine-In Experience</li>
                <li>Online Ordering & Delivery</li>
                <li>Outdoor Catering</li>
                <li>Private Parties & Events</li>
            </ul>
        </div>
    """

# ---------- Gallery ----------
@app.route("/gallery")
def gallery():
    return style + navbar + """
        <div class="container">
            <h1>🍕🍔🍛 Food Gallery</h1>
            <img src="https://source.unsplash.com/200x200/?biryani">
            <img src="https://source.unsplash.com/200x200/?pizza">
            <img src="https://source.unsplash.com/200x200/?burger">
            <img src="https://source.unsplash.com/200x200/?karahi">
            <img src="https://source.unsplash.com/200x200/?dessert">
        </div>
    """

# ---------- Book Table ----------
@app.route("/book")
def book():
    return style + navbar + """
        <div class="container">
            <h1>🪑🍽️ Book a Table</h1>
            <form>
                <input type="text" placeholder="Your Name"><br>
                <input type="number" placeholder="Number of Seats"><br>
                <input type="date"><br>
                <button type="submit">Book Now</button>
            </form>
        </div>
    """

# ---------- About ----------
@app.route("/about")
def about():
    return style + navbar + """
        <div class="container">
            <h1>💫 About Us</h1>
            <p>Amna's Restaurant was founded with love for food and people.</p>
            <p>We serve traditional Pakistani and continental dishes with a modern touch.</p>
        </div>
    """

# ---------- Contact ----------
@app.route("/contact")
def contact():
    return style + navbar + """
        <div class="container">
            <h1>📞 Contact Us</h1>
            <p>📍 Location: Lahore, Pakistan</p>
            <p>📧 Email: info@amnasrestaurant.com</p>
            <p>📱 Phone: +92 300 1234567</p>
        </div>
    """

# ---------- Auto Open Browser ----------
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=True)
