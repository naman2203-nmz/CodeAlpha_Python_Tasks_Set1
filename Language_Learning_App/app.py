from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Mock Database for Lessons (Vocabulary & Grammar)
lessons_data = {
    "vocabulary": [
        {"word": "Hola", "translation": "Hello", "pronunciation": "oh-lah"},
        {"word": "Gracias", "translation": "Thank you", "pronunciation": "grah-syahs"},
        {"word": "Perro", "translation": "Dog", "pronunciation": "pehr-roh"},
        {"word": "Gato", "translation": "Cat", "pronunciation": "gah-toh"},
        {"word": "Agua", "translation": "Water", "pronunciation": "ah-gwah"}
    ],
    "grammar": [
        {"word": "Yo soy estudiante", "translation": "I am a student", "pronunciation": "yoh soy es-too-dyan-teh"},
        {"word": "Me gusta la música", "translation": "I like music", "pronunciation": "meh goos-tah lah moo-see-kah"},
        {"word": "¿Cómo te llamas?", "translation": "What is your name?", "pronunciation": "koh-moh teh yah-mahs"},
        {"word": "Buenos días", "translation": "Good morning", "pronunciation": "bweh-nohs dee-ahs"},
        {"word": "Adiós", "translation": "Goodbye", "pronunciation": "ah-dyohs"}
    ]
}

# Quiz Questions Database
quiz_data = [
    {
        "id": 1,
        "question": "What is the Spanish translation for 'Hello'?",
        "options": ["Gracias", "Hola", "Adiós", "Agua"],
        "correct": "Hola"
    },
    {
        "id": 2,
        "question": "What does 'Perro' mean in English?",
        "options": ["Cat", "Bird", "Dog", "Fish"],
        "correct": "Dog"
    },
    {
        "id": 3,
        "question": "How do you say 'Good morning' in Spanish?",
        "options": ["Buenos días", "Buenas noches", "Cómo te llamas", "Yo soy"],
        "correct": "Buenos días"
    },
    {
        "id": 4,
        "question": "What is the English meaning of 'Agua'?",
        "options": ["Food", "Water", "Milk", "Wine"],
        "correct": "Water"
    }
]

@app.route('/')
def index():
    # Home Page: Shows categories (Vocabulary and Grammar)
    return render_template('index.html')

@app.route('/lessons/<category>')
def lessons(category):
    # Dynamic route to get flashcards based on category
    cards = lessons_data.get(category, [])
    return render_template('lessons.html', category=category.capitalize(), cards=cards)

@app.route('/quiz')
def quiz():
    # Practice Test / Quiz screen
    return render_template('quiz.html', quiz_questions=quiz_data)

if __name__ == '__main__':
    app.run(debug=True)