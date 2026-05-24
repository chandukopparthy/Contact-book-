from flask import Flask, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from pymongo import MongoClient

app = Flask(__name__)

# ---------- MongoDB Setup ----------
# Replace <username>, <password>, <cluster> and <dbname> with your MongoDB Atlas details
client = MongoClient("please replace with your MongoDB Atlas connection string")
db = client['contactbook']
contacts_collection = db['contacts']

# ---------- Routes ----------
@app.route('/')
def index():
    contacts = list(contacts_collection.find())
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['POST'])
def add_contact():
    name = request.form.get('name')
    phone = request.form.get('phone')
    email = request.form.get('email')
    whatsapp = request.form.get('whatsapp')
    instagram = request.form.get('instagram')
    blood = request.form.get('blood')

    contacts_collection.insert_one({
        "name": name,
        "phone": phone,
        "email": email,
        "whatsapp": whatsapp,
        "instagram": instagram,
        "blood": blood
    })
    return redirect(url_for('index'))

@app.route('/delete/<id>')
def delete_contact(id):
    contacts_collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('index'))

# ---------- Run App ----------
if __name__ == '__main__':
    app.run(debug=True)
