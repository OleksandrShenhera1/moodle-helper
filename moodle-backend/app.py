import json
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
import os

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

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
Головне питання: {q.get('question')}

Definitions (визначення які треба зіставити):
{json.dumps(q.get('definitions', []), ensure_ascii=False, indent=2)}

Options (варіанти слів для вибору):
{json.dumps(q.get('options', []), ensure_ascii=False, indent=2)}

Для кожного definition знайди правильний option.
Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"results": [{{"definition_index": 0, "option_index": 5}}, ...]}}
"""
        elif q['type'] == 'multiple':
            prompt = f"""
Питання тесту з кількома правильними відповідями.
Питання: {q.get('question')}

Варіанти відповідей:
{json.dumps(q.get('answers', []), ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"correct_indexes": [0, 2]}}
"""
        elif q['type'] == 'shortanswer':
            prompt = f"""
Питання тесту, де немає готових варіантів відповідей, і треба самостійно вписати число, формулу або коротку фразу.
Питання: {q.get('question')}

Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown. В поле text_answer запиши правильну відповідь максимально коротко (тільки те, що треба вписати в поле):
{{"text_answer": "правильна відповідь"}}
"""
        else: # Якщо це single choice або будь-який інший тип
            prompt = f"""
Питання тесту з однією правильною відповіддю.
Питання: {q.get('question')}

Варіанти відповідей:
{json.dumps(q.get('answers', []), ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON без жодного тексту, пояснень чи markdown:
{{"correct_index": 0}}
"""

        try:
            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=prompt
            )

            text = response.text.strip().replace('```json', '').replace('```', '')
            result = json.loads(text)
            result['type'] = q.get('type')
            results.append(result)
        except Exception as e:
            # Тепер, якщо щось піде не так, сервер не впаде з помилкою 500,
            # а просто поверне помилку для конкретного питання
            error_text = getattr(response, 'text', str(e)) if 'response' in locals() else str(e)
            results.append({'error': 'Не вдалось розпарсити відповідь', 'raw': error_text, 'type': q.get('type')})

    return jsonify({'results': results})


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 8080))
    )