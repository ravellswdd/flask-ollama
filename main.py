import ollama
from flask import Flask, jsonify, request, render_template

app = Flask (__name__)

@app.route("/")
def main():
    return render_template('index.html')

@app.route("/inference", methods=["POST"])
def inference():
    data = request.get_json()

    if "request" not in data:
        return jsonify({"error": "No prompt. Cannot Proceed"}), 400
    
    prompt = data["request"]

    # post response
    response = ollama.generate(
        model='llama3.2:1b',
        prompt=prompt,
        stream=False
    )

    return jsonify({"response": response["response"]}), 200

if __name__ == "__main__":
    app.run(debug=True)