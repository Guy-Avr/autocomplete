import os
import threading
from flask import Flask, jsonify, request, render_template
from text_data import TextDatabase
from autocomplete import AutoCompleter

# --- Paths configuration ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))         # backend/
PROJECT_ROOT = os.path.dirname(BASE_DIR)                      # project root
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")         # frontend/
ARCHIVE_DIR = os.path.join(PROJECT_ROOT, "Archive")           # Archive folder

app = Flask(
    __name__,
    template_folder=os.path.join(FRONTEND_DIR, "templates"),
    static_folder=os.path.join(FRONTEND_DIR, "static")
)

# --- Globals ---
db = None
ac = None
data_loaded = False

# --- Data loading thread ---
def load_data_thread():
    global db, ac, data_loaded
    db = TextDatabase()
    try:
        db.load(ARCHIVE_DIR)  # load cache/cache.pkl or Archive
    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
        return
    ac = AutoCompleter(db)
    data_loaded = True
    print("[INFO] Data loaded successfully.")

# --- Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search_api():
    global ac, data_loaded
    if not data_loaded:
        return jsonify({"error": "Data is still loading"}), 503

    query = request.args.get('q', '').strip()
    if not query:
        return jsonify([])

    results = ac.get_best_k_completions(query)
    output = []
    for r in results:
        output.append({
            "completed_sentence": r.completed_sentence,
            "file": os.path.basename(r.source_text),
            "line": r.offset,
            "score": r.score
        })
    return jsonify(output)

@app.route('/status')
def status():
    return jsonify({"loaded": data_loaded})

if __name__ == '__main__':
    thread = threading.Thread(target=load_data_thread)
    thread.start()
    app.run(debug=True)
