import os
import sys

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def compare_foods(food1, food2):
    """
    Compare two foods across core nutritional metrics.
    Provides neutral, educational comparison without making value judgments.
    """
    nutrients = [
        ('calories', 'Calories', 'kcal', '🔥'),
        ('protein', 'Protein', 'g', '💪'),
        ('carbohydrates', 'Carbohydrates', 'g', '⚡'),
        ('fat', 'Fat', 'g', '🫙'),
        ('fiber', 'Fiber', 'g', '🌾'),
        ('sugar', 'Sugar', 'g', '🍯')
    ]

    metrics = {}
    insights = []

    for key, label, unit, icon in nutrients:
        v1 = float(food1.get(key) or 0)
        v2 = float(food2.get(key) or 0)
        diff = round(abs(v1 - v2), 1)

        # Standardize representation
        higher = 'food1' if v1 > v2 else ('food2' if v2 > v1 else 'equal')

        metrics[key] = {
            'label': label,
            'unit': unit,
            'icon': icon,
            'food1_value': v1,
            'food2_value': v2,
            'diff': diff,
            'higher': higher,
            'pct_diff': round((diff / max(min(v1, v2), 0.1)) * 100, 1) if min(v1, v2) > 0 else 0
        }

    # Generate helpful objective observations
    f1_name = food1.get('name_en', 'Food 1')
    f2_name = food2.get('name_en', 'Food 2')

    if metrics['protein']['higher'] == 'food1' and metrics['protein']['diff'] >= 2.0:
        insights.append(f"{f1_name} provides {metrics['protein']['diff']}g more protein per serving.")
    elif metrics['protein']['higher'] == 'food2' and metrics['protein']['diff'] >= 2.0:
        insights.append(f"{f2_name} provides {metrics['protein']['diff']}g more protein per serving.")

    if metrics['fiber']['higher'] == 'food1' and metrics['fiber']['diff'] >= 1.5:
        insights.append(f"{f1_name} contains higher dietary fiber ({food1.get('fiber')}g vs {food2.get('fiber')}g).")
    elif metrics['fiber']['higher'] == 'food2' and metrics['fiber']['diff'] >= 1.5:
        insights.append(f"{f2_name} contains higher dietary fiber ({food2.get('fiber')}g vs {food1.get('fiber')}g).")

    if metrics['calories']['higher'] == 'food1' and metrics['calories']['diff'] >= 50:
        insights.append(f"{f2_name} has a lower calorie density ({food2.get('calories')} kcal vs {food1.get('calories')} kcal).")
    elif metrics['calories']['higher'] == 'food2' and metrics['calories']['diff'] >= 50:
        insights.append(f"{f1_name} has a lower calorie density ({food1.get('calories')} kcal vs {food2.get('calories')} kcal).")

    return {
        'metrics': metrics,
        'insights': insights
    }

