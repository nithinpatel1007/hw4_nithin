# HW4 - NLP Tasks using spaCy

Student Name:Nithin Gundapu  
Roll No:700772575

##  Question 1

### Task:
Write Python code to:
1. Segment the input text into tokens  
2. Remove stopwords  
3. Apply **lemmatization** (not stemming)  
4. Keep only **verbs** and **nouns** (using POS tags)

**Input text:**
"John enjoys playing football while Mary loves reading books in the library."



**Expected Output Example:**
['John', 'enjoy', 'play', 'football', 'Mary', 'love', 'read', 'book', 'library']

##  Question 2

### Task:
Use Python and any NLP model to:
1. Perform **Named Entity Recognition (NER)**  
2. Detect **pronoun ambiguity** — if the text contains pronouns ("he", "she", "they"), print:  
   `"Warning: Possible pronoun ambiguity detected!"`

**Input text:**
"Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch."


**Expected Output Example:**
Named Entities:
Chris -> PERSON
Alex -> PERSON
Apple -> ORG
California -> GPE
iPhone -> PRODUCT

Warning: Possible pronoun ambiguity detected!


---

## ⚙️ Setup Instructions

### 1. Create and activate virtual environment
```bash
py -3.11 -m venv spacyenv
.\spacyenv\Scripts\activate
2. Install dependencies
bash
Copy code
pip install spacy
python -m spacy download en_core_web_sm
▶️ Run the Scripts
For Question 1:

python problem1.py
For Question 2:

python problem2.py
✅ Expected Folder Structure
cpp
Copy code
hw4_nithin/
│
├── problem1.py
├── problem2.py
├── README.md
└── spacyenv/   (virtual environment folder)
📝 Notes
Make sure to activate the virtual environment before running the scripts.

Tested on Python 3.11 with spaCy v3.7+.

Ensure en_core_web_sm model is downloaded and available.
