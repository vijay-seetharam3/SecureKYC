from flask import Flask, request, render_template, redirect
from db import init_db, insert_user
from kyc_utils import extract_text, match_faces
from blockchain import add_block, get_blockchain
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'

# Initialize the database
init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_kyc():
    name = request.form['name']
    selfie = request.files['selfie']
    id_doc = request.files['id_doc']

    upload_folder = app.config['UPLOAD_FOLDER']

    # Create uploads folder if it doesn't exist
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)

    selfie_path = os.path.join(upload_folder, selfie.filename)
    id_doc_path = os.path.join(upload_folder, id_doc.filename)

    selfie.save(selfie_path)
    id_doc.save(id_doc_path)

    extracted_text = extract_text(id_doc_path)
    face_match = match_faces(selfie_path, id_doc_path)

    if face_match:
        insert_user(name, extracted_text)
        add_block({"name": name, "kyc_verified": True})
        return "KYC Verified ✅"
    else:
        return "Face Mismatch ❌"

if __name__ == '__main__':
    app.run(debug=True)
