from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
import json
from ocr_engine import extract_text_from_pdf
from bill_parser import parse_bill
from claim_rules import claim_decision
from phi_redaction import redact_phi

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Process the PDF
            text = extract_text_from_pdf(filepath)
            bill_data = parse_bill(text)
            claim_result = claim_decision(bill_data)
            safe_text = redact_phi(text)
            
            result = {
                'status': 'success',
                'bill_data': bill_data,
                'claim_result': claim_result,
                'redacted_text': safe_text,
                'original_text': text[:500] + '...' if len(text) > 500 else text
            }
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify(result)
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid file type. Only PDF files are allowed'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
