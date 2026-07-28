# Chemistry Lab Notebook

A local web-based electronic laboratory notebook (ELN) for chemistry experiments.

## Features
- Create, edit, and delete experiment records
- Insert experiment phenomenon photos (drag & drop upload)
- Insert HPLC PDF reports (inline viewer)
- Search by date, project, or keyword
- Timeline view
- All data stored locally

## Setup
```bash
cd /root/.openclaw/workspace/chemistry-lab-notebook
python3 -m venv venv
source venv/bin/activate
pip install flask
python app.py
```

Open browser: http://localhost:5000

## Data Storage
All records and files are stored in `data/` directory:
- `records.json` - experiment records
- `uploads/` - uploaded images and PDFs
