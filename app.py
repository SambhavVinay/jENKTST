from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Folder to store uploaded files
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("upload.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "No file part in request"
    
    file = request.files["file"]
    
    if file.filename == "":
        return "No file selected"
    
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)
    
    return f"File uploaded successfully! Saved at: {filepath}"

if __name__ == "__main__":
    app.run(debug=True)
