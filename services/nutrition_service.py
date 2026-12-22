import os
import sys

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db

PORTION_MULTIPLIERS = {
    'small': 0.6,
    'medium': 1.0,
    'large': 1.5,
    'extra_large': 2.0
}

def get_nutrition_for_portion(food, portion_size='medium', custom_grams=None):
    """
    Calculate adjusted nutrition values for a food dictionary based on portion size or grams.
    """
    base_serving = float(food.get('serving_size_g') or 100)
    
    if custom_grams is not None and float(custom_grams) > 0:
        multiplier = float(custom_grams) / base_serving
        current_grams = float(custom_grams)
    else:
        multiplier = PORTION_MULTIPLIERS.get(portion_size.lower(), 1.0)
        current_grams = round(base_serving * multiplier, 1)

    calories = round(float(food.get('calories') or 0) * multiplier, 1)
    protein = round(float(food.get('protein') or 0) * multiplier, 1)
    carbohydrates = round(float(food.get('carbohydrates') or 0) * multiplier, 1)
    fat = round(float(food.get('fat') or 0) * multiplier, 1)
    fiber = round(float(food.get('fiber') or 0) * multiplier, 1)
    sugar = round(float(food.get('sugar') or 0) * multiplier, 1)

    # Calculate macronutrient caloric ratios
    # Protein: 4 kcal/g, Carbs: 4 kcal/g, Fat: 9 kcal/g
    total_macro_calories = (protein * 4) + (carbohydrates * 4) + (fat * 9)
    if total_macro_calories > 0:
        protein_pct = round(((protein * 4) / total_macro_calories) * 100, 1)
        carbs_pct = round(((carbohydrates * 4) / total_macro_calories) * 100, 1)
        fat_pct = round(((fat * 9) / total_macro_calories) * 100, 1)
    else:
        protein_pct, carbs_pct, fat_pct = 0, 0, 0

    return {
        'calories': calories,
        'protein': protein,
        'carbohydrates': carbohydrates,
        'fat': fat,
        'fiber': fiber,
        'sugar': sugar,
        'multiplier': round(multiplier, 2),
        'portion_size': portion_size,
        'serving_grams': current_grams,
        'protein_pct': protein_pct,
        'carbs_pct': carbs_pct,
        'fat_pct': fat_pct
    }

def search_foods(query_str, category_name=None, is_vegetarian=None, limit=50):
    """
    Search foods across English, Tamil, and Hindi names.
    Supports partial and case-insensitive matching.
    """
    clean_query = f"%{query_str.strip()}%" if query_str else "%"
    
    sql = """
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi, fc.icon AS category_icon
        FROM foods f
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE (f.name_en LIKE ? OR f.name_ta LIKE ? OR f.name_hi LIKE ? OR f.ingredients_en LIKE ? OR f.ingredients_ta LIKE ?)
    """
    params = [clean_query, clean_query, clean_query, clean_query, clean_query]

    if category_name and category_name.lower() != 'all':
        sql += " AND (fc.name_en = ? OR fc.name_ta = ? OR fc.name_hi = ?)"
        params.extend([category_name, category_name, category_name])

    if is_vegetarian is not None:
        sql += " AND f.is_vegetarian = ?"
        params.append(1 if is_vegetarian else 0)

    # Order closest match first
    sql += """
        ORDER BY 
            CASE 
                WHEN LOWER(f.name_en) = LOWER(?) THEN 0
                WHEN LOWER(f.name_en) LIKE LOWER(?) THEN 1
                ELSE 2 
            END,
            f.name_en ASC
        LIMIT ?
    """
    params.extend([query_str.strip() if query_str else "", f"{query_str.strip()}%" if query_str else "%", limit])

    return query_db(sql, params)

def get_food_by_id(food_id):
    """Retrieve full details of a single food by ID."""
    return query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi, fc.icon AS category_icon
        FROM foods f
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE f.id = ?
    """, (food_id,), one=True)

def find_best_match_for_name(food_name):
    """Find the best database match for an AI-recognized food name."""
    if not food_name:
        return None

    # 1. Exact match
    exact = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE LOWER(f.name_en) = LOWER(?) OR f.name_ta = ? OR f.name_hi = ?
        LIMIT 1
    """, (food_name.strip(), food_name.strip(), food_name.strip()), one=True)
    if exact:
        return exact

    # 2. Substring / Like match
    pattern = f"%{food_name.strip()}%"
    matches = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE f.name_en LIKE ? OR f.name_ta LIKE ? OR f.name_hi LIKE ?
        ORDER BY LENGTH(f.name_en) ASC
        LIMIT 5
    """, (pattern, pattern, pattern))

    if matches:
        return matches[0]

    # 3. Keyword token matching
    tokens = [t.strip().lower() for t in food_name.split() if len(t.strip()) > 2]
    for token in tokens:
        token_match = query_db("""
            SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
            FROM foods f
            LEFT JOIN food_categories fc ON f.category_id = fc.id
            WHERE LOWER(f.name_en) LIKE ?
            LIMIT 1
        """, (f"%{token}%",), one=True)
        if token_match:
            return token_match

    return None

def get_all_categories():
    """Retrieve all food categories."""
    return query_db("SELECT * FROM food_categories ORDER BY id ASC")

def get_tamil_specialties():
    """Get foods under Traditional Tamil and Breakfast categories."""
    return query_db("""
        SELECT f.*, fc.name_en AS category_name
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE fc.name_en IN ('Traditional Tamil', 'Breakfast')
        ORDER BY f.is_vegetarian DESC, f.name_en ASC
    """)

