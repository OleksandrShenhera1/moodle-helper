import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY_EXAM"))

MODELS = [
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
]


def ask_gemini_json(prompt: str) -> dict:
    last_err = None
    for model_name in MODELS:
        try:
            resp = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.1,
                ),
            )
            if not resp.text:
                raise ValueError("Порожня відповідь від моделі")
            return json.loads(resp.text)
        except Exception as e:
            last_err = e
            continue
    raise last_err


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json(silent=True) or {}
    questions = data.get("questions", [])
    results = []

    for q in questions:
        q_type = q.get("type", "single")

        if q_type == "matching":
            prompt = f"""
Зістав кожне визначення (definitions) з правильним варіантом (options).
Головне питання: {q.get("question")}

Definitions:
{json.dumps(q.get("definitions", []), ensure_ascii=False, indent=2)}

Options:
{json.dumps(q.get("options", []), ensure_ascii=False, indent=2)}

Поверни JSON формату:
{{"results": [{{"definition_index": 0, "option_index": 5}}]}}
"""
        elif q_type == "multiple":
            prompt = f"""
Обери всі правильні індекси відповідей.
Питання: {q.get("question")}

Варіанти відповідей:
{json.dumps(q.get("answers", []), ensure_ascii=False, indent=2)}

Поверни JSON формату:
{{"correct_indexes": [0, 2]}}
"""
        elif q_type == "shortanswer":
            prompt = f"""
Напиши максимально коротку точну відповідь (число, формулу або коротку фразу) для вписування в поле.
Питання: {q.get("question")}

Поверни JSON формату:
{{"text_answer": "відповідь"}}
"""
        else:
            prompt = f"""
Обери один правильний індекс відповіді.
Питання: {q.get("question")}

Варіанти відповідей:
{json.dumps(q.get("answers", []), ensure_ascii=False, indent=2)}

Поверни JSON формату:
{{"correct_index": 0}}
"""

        try:
            parsed = ask_gemini_json(prompt)
            if not isinstance(parsed, dict):
                raise ValueError("Очікувався JSON-об'єкт")
            parsed["type"] = q_type
            results.append(parsed)
        except Exception as e:
            results.append({
                "type": q_type,
                "error": "Не вдалось отримати коректну відповідь",
                "details": str(e),
            })

    return jsonify({"results": results})


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8080)),
    )