from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# This is our temporary storage (The "Database")
all_expenses = []

@app.route('/')
def index():
    return render_template('index.html', expenses=all_expenses)

@app.route('/add', methods=['POST'])
def add_expense():
    # Grab the data from the HTML form
    name = request.form.get('item_name')
    price = request.form.get('item_price')
    
    # Save it to our list
    all_expenses.append({"item": name, "price": price})
    
    # Go back to the home page to show the new list
    return redirect('/')

@app.route('/delete/<int:index>')
def delete_expense(index):
    global all_expenses
    # Ensure the index is valid before popping
    if 0 <= index < len(all_expenses):
        all_expenses.pop(index)
    return redirect('/')

@app.route('/clear')
def clear_all():
    global all_expenses
    all_expenses = []
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)