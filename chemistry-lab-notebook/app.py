from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
import os
import json
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
UPLOAD_DIR = os.path.join(DATA_DIR, 'uploads')
RECORDS_FILE = os.path.join(DATA_DIR, 'records.json')

ALLOWED_IMAGE = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
ALLOWED_PDF = {'pdf'}

os.makedirs(UPLOAD_DIR, exist_ok=True)

if not os.path.exists(RECORDS_FILE):
    with open(RECORDS_FILE, 'w') as f:
        json.dump([], f)

def load_records():
    try:
        with open(RECORDS_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_records(records):
    with open(RECORDS_FILE, 'w') as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

def allowed_file(filename, allowed_set):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_set

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/records', methods=['GET'])
def get_records():
    records = load_records()
    return jsonify(records)

@app.route('/api/records', methods=['POST'])
def create_record():
    data = request.json
    record = {
        'id': str(uuid.uuid4()),
        'title': data.get('title', ''),
        'purpose': data.get('purpose', ''),
        'project': data.get('project', ''),
        'date': data.get('date', datetime.now().strftime('%Y-%m-%d')),
        'reagents': data.get('reagents', []),
        'steps': data.get('steps', []),
        'results': data.get('results', ''),
        'notes': data.get('notes', ''),
        'images': [],
        'pdfs': [],
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    records = load_records()
    records.insert(0, record)
    save_records(records)
    return jsonify(record)

@app.route('/api/records/<record_id>', methods=['PUT'])
def update_record(record_id):
    data = request.json
    records = load_records()
    for r in records:
        if r['id'] == record_id:
            r['title'] = data.get('title', r['title'])
            r['purpose'] = data.get('purpose', r.get('purpose', ''))
            r['project'] = data.get('project', r['project'])
            r['date'] = data.get('date', r['date'])
            r['reagents'] = data.get('reagents', r.get('reagents', []))
            r['steps'] = data.get('steps', r.get('steps', []))
            r['results'] = data.get('results', r['results'])
            r['notes'] = data.get('notes', r['notes'])
            r['updated_at'] = datetime.now().isoformat()
            save_records(records)
            return jsonify(r)
    return jsonify({'error': 'Record not found'}), 404

@app.route('/api/records/<record_id>', methods=['DELETE'])
def delete_record(record_id):
    records = load_records()
    records = [r for r in records if r['id'] != record_id]
    save_records(records)
    return jsonify({'success': True})

@app.route('/api/records/<record_id>/upload', methods=['POST'])
def upload_file(record_id):
    records = load_records()
    record = None
    for r in records:
        if r['id'] == record_id:
            record = r
            break
    if not record:
        return jsonify({'error': 'Record not found'}), 404

    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400

    ext = file.filename.rsplit('.', 1)[1].lower()
    safe_name = secure_filename(file.filename)
    unique_name = f"{uuid.uuid4().hex}_{safe_name}"
    filepath = os.path.join(UPLOAD_DIR, unique_name)
    file.save(filepath)

    if ext in ALLOWED_IMAGE:
        record['images'].append({'filename': unique_name, 'original_name': safe_name, 'description': request.form.get('description', '')})
    elif ext in ALLOWED_PDF:
        record['pdfs'].append({'filename': unique_name, 'original_name': safe_name, 'description': request.form.get('description', '')})
    else:
        os.remove(filepath)
        return jsonify({'error': 'Unsupported file type'}), 400

    save_records(records)
    return jsonify({'success': True, 'filename': unique_name})

@app.route('/api/records/<record_id>/delete_file', methods=['POST'])
def delete_file(record_id):
    data = request.json
    filename = data.get('filename')
    records = load_records()
    for r in records:
        if r['id'] == record_id:
            r['images'] = [img for img in r['images'] if img['filename'] != filename]
            r['pdfs'] = [pdf for pdf in r['pdfs'] if pdf['filename'] != filename]
            save_records(records)
            filepath = os.path.join(UPLOAD_DIR, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'success': True})
    return jsonify({'error': 'Record not found'}), 404

@app.route('/uploads/<filename>')
def serve_upload(filename):
    return send_from_directory(UPLOAD_DIR, filename)

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '').lower()
    records = load_records()
    if not query:
        return jsonify(records)
    filtered = []
    for r in records:
        searchable = ' '.join([
            r.get('title', ''),
            r.get('purpose', ''),
            r.get('project', ''),
            r.get('results', ''),
            r.get('notes', ''),
            r.get('date', ''),
            ' '.join([reag.get('name', '') for reag in r.get('reagents', [])]),
            ' '.join([step.get('action', '') + step.get('observation', '') for step in r.get('steps', [])]),
            ' '.join([img.get('description', '') for img in r.get('images', [])]),
            ' '.join([pdf.get('description', '') for pdf in r.get('pdfs', [])])
        ]).lower()
        if query in searchable:
            filtered.append(r)
    return jsonify(filtered)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)
