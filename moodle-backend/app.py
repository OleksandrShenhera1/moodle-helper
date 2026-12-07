
import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY_EXAM")
)

PRIMARY_MODEL = "gemini-3.1-flash-lite"
FALLBACK_MODEL = "gemini-3.5-flash-lite"


def get_available_model():
    """Перевіряє доступність основної моделі та обирає fallback за потреби."""
    try:
        client.models.generate_content(
            model=PRIMARY_MODEL,
            contents="Reply with OK"
        )
        print(f"[GEMINI] Використовуємо {PRIMARY_MODEL}")
        return PRIMARY_MODEL

    except Exception as e:
        print(f"[GEMINI] {PRIMARY_MODEL} недоступна: {e}")
        print(f"[GEMINI] Перемикаємося на {FALLBACK_MODEL}")
        return FALLBACK_MODEL


@app.route('/check', methods=['POST'])
def check():
    data = request.json
    questions = data.get('questions', [])

    # Визначаємо доступну модель
    model = get_available_model()

    results = []

    for q in questions:
        if q['type'] == 'matching':
            prompt = f"""
Ти отримуєш matching завдання де треба зіставити визначення з правильним словом.
Головне питання: {q.get('question')}

Definitions:
{json.dumps(q.get('definitions', []), ensure_ascii=False, indent=2)}

Options:
{json.dumps(q.get('options', []), ensure_ascii=False, indent=2)}

Для кожного definition знайди правильний option.
Поверни ТІЛЬКИ JSON:
{{"results": [{{"definition_index": 0, "option_index": 5}}]}}
"""

        elif q['type'] == 'multiple':
            prompt = f"""
Питання тесту з кількома правильними відповідями.
Питання: {q.get('question')}

Варіанти відповідей:
{json.dumps(q.get('answers', []), ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON:
{{"correct_indexes": [0, 2]}}
"""

        elif q['type'] == 'shortanswer':
            prompt = f"""
Питання тесту, де немає готових варіантів відповідей.
Питання: {q.get('question')}

Поверни ТІЛЬКИ JSON. В поле text_answer запиши правильну відповідь максимально коротко:
{{"text_answer": "правильна відповідь"}}
"""

        else:
            prompt = f"""
Питання тесту з однією правильною відповіддю.
Питання: {q.get('question')}

Варіанти відповідей:
{json.dumps(q.get('answers', []), ensure_ascii=False, indent=2)}

Поверни ТІЛЬКИ JSON:
{{"correct_index": 0}}
"""

        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            text = response.text.strip()
            text = text.replace('```json', '').replace('```', '')

            result = json.loads(text)
            result['type'] = q.get('type')

            results.append(result)

        except Exception as e:
            results.append({
                'error': 'Не вдалось отримати або розпарсити відповідь',
                'raw': str(e),
                'type': q.get('type')
            })

    return jsonify({
        'model': model,
        'results': results
    })


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 8080))
    )
