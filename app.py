from flask import Flask, render_template, request, jsonify
from semantic_search import search_ipc
from summarizer import summarize_text
import PyPDF2

app = Flask(__name__)


# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- CHATBOT ---------------- #

@app.route("/ask", methods=["POST"])
def ask():

    data = request.json
    user_query = data["message"].lower()


    # ---- simple keyword normalization ---- #

    if "stolen" in user_query or "stole" in user_query:
        user_query = "theft law"

    if "bike stolen" in user_query:
        user_query = "theft punishment"

    if "phone stolen" in user_query:
        user_query = "theft law"

    if "cheated" in user_query:
        user_query = "cheating law"


    # ---- semantic search ---- #

    result = search_ipc(user_query)

    if result is None:
        return jsonify({
            "message": "Sorry, I can only answer questions related to IPC laws."
        })


    return jsonify({
        "section": result["section"],
        "offense": result["offense"],
        "description": result["description"],
        "punishment": result["punishment"]
    })


# ---------------- PDF TEXT EXTRACTION ---------------- #

def extract_pdf_text(file):

    reader = PyPDF2.PdfReader(file)

    text = ""

    for page in reader.pages:

        content = page.extract_text()

        if content:
            text += content

    return text


# ---------------- SUMMARIZATION ---------------- #

@app.route("/summarize", methods=["POST"])
def summarize():

    if "file" not in request.files:
        return jsonify({"summary": "No file uploaded."})

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"summary": "No file selected."})

    text = extract_pdf_text(file)

    if text.strip() == "":
        return jsonify({
            "summary": "No readable text found in this PDF."
        })

    summary = summarize_text(text)

    return jsonify({"summary": summary})


# ---------------- RUN SERVER ---------------- #

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)