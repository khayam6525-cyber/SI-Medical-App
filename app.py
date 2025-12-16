from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import os
from ai_engine import predict_skin, calculate_dosage
# برای استفاده از OpenAI نیاز به نصب کتابخانه openai دارید: pip install openai
import openai 

app = Flask(__name__)

# تنظیم کلید API (جایگزین کردن با کلید واقعی)
openai.api_key = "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"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/skin", methods=["POST"])
def skin():
    if 'image' not in request.files:
        return jsonify({"error": "فایلی ارسال نشده است"}), 400
    file = request.files["image"]
    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
    return jsonify(predict_skin(img))

@app.route("/dosage", methods=["POST"])
def dosage():
    geneA = request.form.get("geneA")
    geneB = request.form.get("geneB")
    weight = float(request.form.get("weight", 0))
    return jsonify({"dose": calculate_dosage(geneA, geneB, weight)})

@app.route("/ask_ai", methods=["POST"])
def ask_ai():
    user_message = request.form.get("message")
    try:
        # فراخوانی API مدل GPT
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_message}]
        )
        answer = response.choices[0].message.content
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": "خطا در برقراری ارتباط با هوش مصنوعی."}), 500

if __name__ == "__main__":
    # اجرای برنامه روی پورت 5000
    app.run(debug=True, host="0.0.0.0", port=5000)