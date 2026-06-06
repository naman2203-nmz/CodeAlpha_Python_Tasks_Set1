from flask import Flask, render_template
import random

app = Flask(__name__)

quotes = [
    {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
    {"text": "Success is not final, failure is not fatal: It is the courage to continue that counts.", "author": "Winston Churchill"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
    {"text": "Your time is limited, so don't waste it living someone else's life.", "author": "Steve Jobs"},
    {"text": "Strive not to be a success, but rather to be of value.", "author": "Albert Einstein"},
    {"text": "The mind is everything. What you think you become.", "author": "Buddha"},
    {"text": "In the middle of difficulty lies opportunity.", "author": "Albert Einstein"},
    {"text": "It always seems impossible until it's done.", "author": "Nelson Mandela"}
]

@app.route('/')
def index():
    selected_quote = random.choice(quotes)
    return render_template('index.html', quote=selected_quote)

if __name__ == '__main__':
    app.run(debug=True)