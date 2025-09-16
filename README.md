# Autocomplete Project

This project implements a **fast and robust autocomplete system** that suggests completions based on a corpus of text files (`.txt`). It uses **character trigrams** for indexing sentences and supports fuzzy matching with up to one fix (replace, add, or delete).

## Features

- Loads and normalizes text files from a folder structure.
- Stores each line as a sentence with metadata:
  - Original text
  - File path
  - Line number
  - Normalized text
- **Forward Trigram Index**: fast candidate retrieval using 3-character sequences from start to end.
- **Reverse Trigram Index**: additional index using 3-character sequences from end to start.
  Improves recall when queries contain typos or errors at the beginning.
- Fuzzy substring scoring allowing at most **one edit**.
- Returns the top-k autocomplete suggestions, sorted by score and then alphabetically.
- Pickle caching for faster subsequent loads.

---

## Folder Structur
```
.
├── backend/
│ ├── app.py          # Flask web app
│ ├── main.py         # Terminal autocomplete interface
│ ├── text_data.py    # Text database and trigram indexing
│ ├── autocomplete.py # Autocomplete logic
│ ├── scoring.py      # Matching & scoring functions
│ └── models.py       # Data classes for matches
├── frontend/
│ ├── templates/
│ │ └── index.html
│ └── static/
│ ├── css/
| | └── style.css
│ └── js/
| | └── script.js
├── Archive/ # Text files (.txt) for building database
├── cache/   # cache.pkl will be created here
├── tests/   # test files
├── .gitignore
└── README.md
```

## Installation
1. Make sure you have **Python 3.10+** installed.  
2. Install dependencies: 
```bash
pip install -r requirements.txt
```

## How to Run
### 1. Prepare Data
* Place your .txt files inside the Archive/ folder in the root of the project.
* Each line in the text files is treated as a separate sentence for autocomplete.

### 2. Initial Run (Build Cache)
* On the first run, the system will create a cache file (cache/cache.pkl) for faster subsequent queries.
**Terminal interface:**
```bash
python backend/main.py
```
**Web interface (Flask):**
```bash
python backend/app.py
```
The Flask web app will be available at http://localhost:5000.

### 3. Using the Autocomplete
**Terminal Example**
```
Type your query and press Enter.
Type 'exit' to quit.
query: hello worl
 1.  20  """A callback to print 'Hello World' and stop the event loop"""  [File: asyncio-eventloop.txt, Line: 1476]
 2.  20  "'Hello, world.'"  [File: inputoutput.txt, Line: 68]
 3.  20  "Hello world!"  [File: rfc8259.txt, Line: 706]
 4.  20  "Hello World" =~ /o W/;  [File: perl-all-en-5.8.5.txt, Line: 3033]
 5.  20  "Hello World" =~ /o/;  [File: perl-all-en-5.8.5.txt, Line: 3037]
```

**Web Example**
![Autocomplete Web Demo](assets/images/autocomplete-demo.gif)
* Open http://localhost:5000 in a browser.
* Enter a query and view top autocomplete suggestions instantly.

## Notes
* Always ensure Archive/ contains your .txt files before the first run.
* Subsequent runs will load data from cache/cache.pkl if it exists.
* To reset the cache, delete cache/cache.pkl and rerun the program.