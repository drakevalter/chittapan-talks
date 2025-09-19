
from flask import Flask, render_template,request,jsonify
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        content = request.get_json()
        question = content.get('question', '')
        if not question:
            return jsonify({'answer': '', 'status': 'error', 'message': 'No question provided'}), 400
        try:
            resp = client.models.generate_content(
                model="gemini-2.5-flash", contents=question
            )
            answer = getattr(resp, 'text', None)
            if not answer:
                answer = str(resp)
            return jsonify({'answer': answer, 'status': 'success'})
        except Exception as e:
            return jsonify({'answer': '', 'status': 'error', 'message': str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True)