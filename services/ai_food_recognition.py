import os
import base64
import json
import requests
import sys

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

def analyze_food_image(image_path):
    """
    Analyze a food image using Google Gemini Vision API (or fallback if key not configured).
    Returns a dictionary with:
    - success (bool)
    - is_food (bool)
    - food_name (str)
    - confidence (float)
    - alternatives (list)
    - category (str)
    - estimated_serving (str)
    - notes (str)
    """
    if not os.path.exists(image_path):
        return {
            'success': False,
            'error': 'Image file not found.',
            'is_food': False,
            'food_name': None,
            'confidence': 0.0,
            'alternatives': []
        }

    api_key = Config.GEMINI_API_KEY
    
    # If no valid API key is configured, return a helpful friendly message allowing manual selection
    if not api_key or api_key.strip() in ('', 'your_gemini_api_key_here', 'your_api_key_here'):
        # We can still provide smart fallback based on image or instruct user to search
        return {
            'success': False,
            'error': 'AI vision recognition requires a GEMINI_API_KEY in .env. You can easily search and select your food manually below!',
            'is_food': None,
            'food_name': None,
            'confidence': 0.0,
            'alternatives': []
        }

    try:
        with open(image_path, 'rb') as f:
            image_bytes = f.read()
            image_b64 = base64.b64encode(image_bytes).decode('utf-8')

        ext = os.path.splitext(image_path)[1].lower()
        mime_map = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.webp': 'image/webp'
        }
        mime_type = mime_map.get(ext, 'image/jpeg')

        prompt = """Analyze this image and identify the food item(s) present, with special expertise in Indian cuisine and Tamil Nadu regional foods (such as Dosa, Masala Dosa, Idli, Pongal, Vada, Upma, Poori, Biryani, Curd Rice, Sambar Rice, Lemon Rice, Ragi Kali, Kambu Koozh, Paniyaram, etc.).

Respond ONLY with a valid JSON object without markdown fences, code blocks, or preamble.
The JSON must follow this exact schema:
{
  "is_food": true,
  "food_name": "Standard English dish name, e.g. Masala Dosa",
  "confidence": 0.95,
  "category": "Breakfast / Rice Dishes / Snacks / Non-Vegetarian / Traditional Tamil / Fruits / Sweets & Desserts / Vegetables",
  "alternatives": ["Plain Dosa", "Rava Dosa"],
  "estimated_serving": "1 medium serving",
  "notes": "Crispy golden crepe with potato masala filling"
}

If the image is NOT food, respond with:
{
  "is_food": false,
  "food_name": null,
  "confidence": 0.0,
  "category": null,
  "alternatives": [],
  "estimated_serving": null,
  "notes": "No food detected in this image."
}"""

        # Call Gemini REST API (gemini-1.5-flash or gemini-2.5-flash)
        endpoints = [
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}",
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
        ]

        payload = {
            "contents": [{
                "parts": [
                    {"text": prompt},
                    {
                        "inline_data": {
                            "mime_type": mime_type,
                            "data": image_b64
                        }
                    }
                ]
            }],
            "generationConfig": {
                "temperature": 0.2,
                "maxOutputTokens": 400
            }
        }

        response = None
        last_error = None
        for endpoint in endpoints:
            try:
                res = requests.post(endpoint, json=payload, timeout=25)
                if res.status_code == 200:
                    response = res
                    break
                else:
                    last_error = f"API returned status {res.status_code}: {res.text[:150]}"
            except Exception as e:
                last_error = str(e)

        if not response:
            return {
                'success': False,
                'error': f'AI Service temporarily unavailable ({last_error}). Please use manual search.',
                'is_food': None,
                'food_name': None,
                'confidence': 0.0,
                'alternatives': []
            }

        res_json = response.json()
        raw_text = res_json.get('candidates', [{}])[0].get('content', {}).get('parts', [{}])[0].get('text', '').strip()

        # Clean markdown code blocks if any
        if raw_text.startswith('```'):
            lines = raw_text.split('\n')
            if lines[0].startswith('```'):
                lines = lines[1:]
            if lines and lines[-1].startswith('```'):
                lines = lines[:-1]
            raw_text = '\n'.join(lines).strip()

        data = json.loads(raw_text)

        return {
            'success': True,
            'is_food': data.get('is_food', True),
            'food_name': data.get('food_name'),
            'confidence': float(data.get('confidence', 0.90)),
            'category': data.get('category'),
            'alternatives': data.get('alternatives', []),
            'estimated_serving': data.get('estimated_serving', '1 medium serving'),
            'notes': data.get('notes', '')
        }

    except json.JSONDecodeError:
        return {
            'success': False,
            'error': 'Could not parse AI response. Please select the food from the search bar.',
            'is_food': None,
            'food_name': None,
            'confidence': 0.0,
            'alternatives': []
        }
    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': 'AI vision request timed out. Please try again or search manually.',
            'is_food': None,
            'food_name': None,
            'confidence': 0.0,
            'alternatives': []
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Recognition error: {str(e)}',
            'is_food': None,
            'food_name': None,
            'confidence': 0.0,
            'alternatives': []
        }

