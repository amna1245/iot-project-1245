from flask import Flask
import webbrowser
import threading

app = Flask(__name__)

@app.route("/")
def home():
    return """
        <h1>Welcome to Amna's Restaurant 🍽️</h1>
        <p>Delicious food, cozy atmosphere, and the best service in town!</p>
        <a href='/menu'>Menu</a> | 
        <a href='/about'>About</a> | 
        <a href='/contact'>Contact</a>
    """

@app.route("/menu")
def menu():
    return """
        <h1>Our Menu 📖</h1>
        <ul>
            <li>Chicken Biryani - Rs. 350</li>
            <li>Beef Karahi - Rs. 800</li>
            <li>Pizza Margherita - Rs. 1200</li>
            <li>Cheese Burger - Rs. 450</li>
            <li>Cold Drink - Rs. 80</li>
        </ul>
        <a href='/'>Home</a>
    """

@app.route("/about")
def about():
    return """
        <h1>About Us 💫</h1>
        <p>Amna's Restaurant was founded with love for food and people.</p>
        <p>We serve traditional Pakistani and continental dishes with a modern touch.</p>
        <a href='/'>Home</a>
    """

@app.route("/contact")
def contact():
    return """
        <h1>Contact Us 📞</h1>
        <p>📍 Location: Lahore, Pakistan</p>
        <p>📧 Email: info@amnasrestaurant.com</p>
        <p>📱 Phone: +92 300 1234567</p>
        <a href='/'>Home</a>
    """

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=True)
