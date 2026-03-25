#!/usr/bin/env python3

import os
from google import genai
from flask import Flask, request, jsonify
from flask_cors import CORS

client = genai.Client()
app = Flask(__name__)
CORS(app)

@app.route('/conversation', methods=['POST'])
def conversation():
    body = request.get_json()
    message = body['message']

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=message,
    )

    reply = jsonify({'reply': response.text})
    return reply

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))