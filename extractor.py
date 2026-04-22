import json
import os
import time
import re
import requests
from pydantic import ValidationError
from schema import ReviewSchema


# 🔥 STRICT PROMPT
PROMPT_TEMPLATE = """
You are a strict JSON generator.

Extract structured information from the given product review.

Return ONLY valid JSON.
Do NOT include any explanation, text, or markdown.
Do NOT say anything before or after JSON.

Output format:

{
  "review_id": "string",
  "product_id": "string",
  "reviewer_name": "string or null",
  "rating": number or null,
  "review_title": "string or null",
  "review_text": "string",
  "sentiment": "positive" | "negative" | "neutral",
  "key_positive_features": ["string"],
  "key_negative_issues": ["string"],
  "recommend_product": true or false
}

Rules:
- If missing → use null or []
- Do not invent data
- Keep JSON valid

Review:
{review_text}
"""


# 🔁 Call Ollama
def call_llm(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0
                }
            }
        )
        return response.json()["response"]

    except Exception as e:
        print("❌ Ollama connection error:", e)
        return None


# 🔥 Robust JSON extraction
def extract_json(text):
    if not text:
        raise ValueError("Empty response")

    text = text.strip()
    text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except:
        pass

    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON found")


# 🔍 Main extraction
def extract_review(review_text, index):
    prompt = PROMPT_TEMPLATE.replace("{review_text}", review_text)

    try:
        raw_output = call_llm(prompt)
        data = extract_json(raw_output)

        # ✅ Auto-fill missing fields
        if not data.get("review_id"):
            data["review_id"] = f"R{index:04d}"

        if not data.get("product_id"):
            data["product_id"] = f"PROD{100 + index}"

        validated = ReviewSchema(**data)
        return validated.model_dump()

    except json.JSONDecodeError:
        print("❌ Invalid JSON format")
        return None

    except ValidationError as e:
        print("❌ Schema validation failed:", e)
        return None

    except Exception as e:
        print("❌ Unexpected error:", e)
        return None


# 🔁 Retry + fallback (IMPORTANT)
def safe_extract(review_text, index, retries=2):
    for attempt in range(retries):
        result = extract_review(review_text, index)
        if result:
            return result

        print(f"🔁 Retry {attempt+1}...")
        time.sleep(1)

    # ✅ FALLBACK (always valid schema)
    print("⚠️ Using fallback output")
    return {
        "review_id": f"R{index:04d}",
        "product_id": f"PROD{100 + index}",
        "reviewer_name": None,
        "rating": None,
        "review_title": None,
        "review_text": review_text,
        "sentiment": "neutral",
        "key_positive_features": [],
        "key_negative_issues": [],
        "recommend_product": False
    }


# 📂 Process reviews
def process_reviews():
    if not os.path.exists("output_jsons"):
        os.makedirs("output_jsons")

    with open("sample_reviews.txt", "r", encoding="utf-8") as f:
        reviews = f.readlines()

    for i, review in enumerate(reviews):
        review = review.strip()
        if not review:
            continue

        print(f"📄 Processing review {i+1}...")

        result = safe_extract(review, i + 1)

        output_path = f"output_jsons/review_{i+1}.json"

        with open(output_path, "w", encoding="utf-8") as out:
            json.dump(result, out, indent=2)

        print(f"✅ Saved: {output_path}")


# 🚀 Run
if __name__ == "__main__":
    process_reviews()