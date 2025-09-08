from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Sample menu items
MENU_ITEMS = [
    {"name": "Espresso", "description": "Pure coffee essence", "price": 4.00},
    {"name": "Americano", "description": "Espresso with hot water", "price": 4.50},
    {"name": "Latte", "description": "Espresso with steamed milk", "price": 5.00},
    {"name": "Cappuccino", "description": "Espresso with foamy milk", "price": 5.25},
    {"name": "Mocha", "description": "Espresso with chocolate", "price": 5.75},
    {"name": "Cold Brew", "description": "Smooth cold coffee", "price": 5.50}
]

# Survey questions
SURVEY_QUESTIONS = {
    1: {"question": "Have you ever tried coffee?", "subtitle": "(Your answer will guide the rest of the questions.)",
        "options": [{"value": "A","label":"Yes, I drink it regularly","icon":"☕"},
                    {"value":"B","label":"Yes, occasionally","icon":"🫖"},
                    {"value":"C","label":"No, I've never tried it","icon":"🚫"}]},
    2: {"question": "What do you drink coffee for?",
        "options":[{"value":"A","label":"To feel awake or energetic","icon":"⚡"},
                   {"value":"B","label":"To enjoy the flavor or ritual","icon":"🌟"},
                   {"value":"C","label":"To relax or socialize","icon":"💬"}]},
    3: {"question": "What type of coffee do you usually prefer?",
        "options":[{"value":"A","label":"Black / Espresso / Americano","icon":"⚫"},
                   {"value":"B","label":"Milk-based (Latte, Cappuccino)","icon":"🥛"},
                   {"value":"C","label":"Flavored / sweetened drinks (Mocha, etc.)","icon":"🍫"}]},
    4: {"question":"Where do you usually get your coffee?",
        "options":[{"value":"A","label":"Brew at home","icon":"🏠"},
                   {"value":"B","label":"Cafes or coffee shops","icon":"☕"},
                   {"value":"C","label":"Instant or vending machine coffee","icon":"📦"}]},
    5: {"question":"What matters most in your coffee experience?",
        "options":[{"value":"A","label":"Taste and quality","icon":"👌"},
                   {"value":"B","label":"Convenience and speed","icon":"⚡"},
                   {"value":"C","label":"Price","icon":"💰"}]},
    6: {"question":"What kind of experience do you want from a daily drink brand like Okaru?",
        "options":[{"value":"A","label":"Warm and comforting","icon":"🤗"},
                   {"value":"B","label":"Fast and energizing","icon":"⚡"},
                   {"value":"C","label":"Unique and expressive","icon":"✨"}]},
    7: {"question":"Why haven't you tried coffee?",
        "options":[{"value":"A","label":"I don't like the taste or smell","icon":"👃"},
                   {"value":"B","label":"Health reasons / personal preference","icon":"💚"},
                   {"value":"C","label":"Never felt the need","icon":"🤷"}]},
    8: {"question":"What do you usually drink instead?",
        "options":[{"value":"A","label":"Tea or herbal drinks","icon":"🍵"},
                   {"value":"B","label":"Juices / soft drinks","icon":"🥤"},
                   {"value":"C","label":"Water or nothing in particular","icon":"💧"}]},
    9: {"question":"Would you ever try coffee if it matched your taste?",
        "options":[{"value":"A","label":"Yes, if it's mild or sweet","icon":"🍯"},
                   {"value":"B","label":"Maybe, depends on how it's made","icon":"🤔"},
                   {"value":"C","label":"No, not interested","icon":"❌"}]},
}

# Routes
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/philosophy')
def philosophy():
    return render_template('philosophy.html')

@app.route('/order')
def order():
    return render_template('order.html', menu_items=MENU_ITEMS)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/survey', methods=['GET','POST'])
def survey():
    if request.method=='POST':
        current = int(request.form.get('current_question'))
        ans = request.form.get('answer')
        if 'answers' not in session:
            session['answers'] = {}
        session['answers'][f'q{current}'] = ans

        # Determine next question
        if current==1 and ans=='C':
            next_q = 7
        elif current==7:
            next_q = 8
        elif current==8:
            next_q = 9
        elif current==9 or current==6:
            return redirect(url_for('hall_of_fame'))
        elif current==5:
            next_q = 6
        else:
            next_q = current+1
        return redirect(url_for('survey', question=next_q))
    
    q_num = int(request.args.get('question',1))
    question = SURVEY_QUESTIONS.get(q_num)
    if not question:
        return redirect(url_for('hall_of_fame'))
    return render_template('survey.html', question=question, current_question=q_num)

@app.route('/hall-of-fame', methods=['GET','POST'])
def hall_of_fame():
    if request.method=='POST':
        name = request.form.get('name')
        email = request.form.get('email')
        return render_template('thank_you.html', name=name, email=email, success=True)
    return render_template('hall_of_fame.html')

@app.route('/check_order_status', methods=['POST'])
def check_order_status():
    order_number = request.form.get('order_number')
    if order_number:
        return jsonify({"status":"Processing","message":f"Your order {order_number} is being prepared"})
    return jsonify({"error":"Please enter an order number"})

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    item_name = request.form.get('item_name')
    quantity = int(request.form.get('quantity',1))
    return jsonify({"success":True,"message":f"{quantity} {item_name}(s) added to cart"})

if __name__=='__main__':
    app.run(debug=True)
