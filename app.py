from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for contacts (for demonstration)
# In a real application, you would use a database
contacts = []

@app.route('/')
def index():
    return render_template('index.html', contacts=contacts, results=None)

@app.route('/add', methods=['POST'])
def add_contact():
    name = request.form['name']
    phone = request.form['phone']
    
    # Check if contact already exists
    for contact in contacts:
        if contact['name'] == name:
            # Update existing contact
            contact['phone'] = phone
            break
    else:
        # Add new contact
        contacts.append({'name': name, 'phone': phone})
    
    return redirect(url_for('index'))

@app.route('/search', methods=['POST'])
def search_contact():
    search_term = request.form['search']
    results = []
    
    for contact in contacts:
        if search_term.lower() in contact['name'].lower():
            results.append((contact['name'], contact['phone']))
    
    return render_template('index.html', contacts=contacts, results=results)

if __name__ == '__main__':
    app.run(debug=True)