import json
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
import os

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY_EXAM"))


@app.route('/check', methods=['POST'])
def check():
    data = request.json
    questions = data.get('questions', [])

    results = []
    for q in questions:
        if q['type'] == 'matching':
            prompt = f"""
Ти отримуєш matching завдання де треба зіставити визначення з правильним словом.
Головне питання: {q['question']}

Definitions (визначення які треба зіставити):
{json.dumps(q['definitions'], ensure_ascii=False, indent=2)}

Options (варіанти слів для вибору):
{json.dumps(q['options'], ensure_ascii=False, indent=2)}

Для кожного definition знайди правильний option.
Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"results": [{{"definition_index": 0, "option_index": 5}}, ...]}}
"""
        elif q['type'] == 'multiple':
            prompt = f"""
Питання тесту з кількома правильними відповідями.
Питання: {q['question']}

Варіанти відповідей:
{json.dumps(q['answers'], ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"correct_indexes": [0, 2]}}
"""
        else:
            prompt = f"""
Питання тесту з однією правильною відповіддю.
Питання: {q['question']}

Варіанти відповідей:
{json.dumps(q['answers'], ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"correct_index": 0}}
"""

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        try:
            text = response.text.strip().replace('```json', '').replace('```', '')
            result = json.loads(text)
            result['type'] = q['type']
            results.append(result)
        except:
            results.append({'error': 'Не вдалось розпарсити відповідь', 'raw': response.text, 'type': q['type']})

    return jsonify({'results': results})


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 8080))
    )