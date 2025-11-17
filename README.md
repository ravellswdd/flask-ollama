# Flask + Ollama API

This is a simple project about applying Ollama to Flask API in order to run a language model (llama3.2:1b).

This README explains how to install dependencies, run the Flask app, and test the API.

---

## 1. Installation

### **Prerequisites**

- Python **3.10.9** or **higher**
- Virtual environment (optional but recommended)
- Ollama installed on your machine

### **Steps**

#### **1. Create & Activate Virtual Environment**

```sh
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\\Scripts\\activate    # Windows
```

#### **2. Install Python Dependencies**

There is a `requirements.txt` file containing:

```
flask
ollama
```

Then install:

```sh
pip install -r requirements.txt
```

#### **3. Make Sure Ollama Is Installed and Model Pulled**

```sh
ollama pull llama3.2:1b
```

---

## 2. Running the Flask App

Make sure your virtual environment is activated, then run:

```sh
python main.py
```

Flask will start at:

```
http://127.0.0.1:5000/
```

---

## 3. Testing the API

### **Test Using cURL**

```sh
curl -X POST http://127.0.0.1:5000/inference \
    -H "Content-Type: application/json" \
    -d '{"request": "Hello"}'
```

You will get a response similar to:

```json
{
  "response": "Hello! How can ..."
}
```

### **Test Using Postman / Thunder Client**

- Method: **POST**
- URL: `http://127.0.0.1:5000/inference`
- Body: JSON

```json
{
  "request": "Hello from API"
}
```

You will get a response similar to:

```json
{
  "response": "Generated text ..."
}
```

---

## 4. Project Structure Example

```
project/
│ main.py
│ requirements.txt
└── templates/
    └── index.html
```

---

## 5. Notes

- Make sure Ollama is running before calling the API.
- If you change model name, update `model='llama3.2:1b'` in your code.
- If you want to use the UI Visualization, make sure your templates/index.html file exists and Flask can render it properly.

Then open this URL in your browser:
```
http://127.0.0.1:5000/
```
If the page does not load, check:
- Your templates/ folder is in the same directory as app.py
- The file is named exactly index.html
- Flask is running without errors