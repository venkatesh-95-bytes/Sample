# FoodLens AI — Intelligent Food Recognition & Multilingual Nutrition Explorer

> **"See Your Food. Understand Its Nutrition."**  
> A full-stack Artificial Intelligence web application tailored for Indian and Tamil Nadu cuisine, supporting **English**, **Tamil (தமிழ்)**, and **Hindi (हिंदी)**.

---

## 🌟 Project Overview

**FoodLens AI** is an intelligent nutrition platform that bridges the gap between modern computer vision and traditional regional Indian cuisine. Built from scratch with **Python, Flask, SQLite, and vanilla modern JavaScript**, it allows users to upload or capture food photos, automatically recognizes the dish, calculates estimated macronutrients, and adjusts values across multiple portion sizes.

### Target Audience
- College students and fitness enthusiasts
- Families and individuals interested in dietary mindfulness
- Tamil-speaking and Hindi-speaking audiences looking for authentic regional food nutrition
- Anyone seeking an educational, non-restrictive understanding of everyday Indian meals

---

## 🚀 Key Features

1. **AI Food Image Recognition**
   - Upload food photos from local storage, drag-and-drop, or use the mobile camera (`capture="environment"`).
   - High-precision identification of South Indian staples (e.g., Masala Dosa, Idli, Pongal, Vada, Upma, Biryani, Ragi Kali, Kambu Koozh).
   - Alternative matches suggested when uncertain; graceful manual search fallback with instant autocomplete.
2. **Tamil Food Recognition & Heritage Library**
   - Comprehensive database of authentic Tamil Nadu breakfast dishes, variety rice, traditional millets (Kambu, Ragi, Thinai), kootu, and poriyal.
   - Grounded nutritional facts: Calories, Protein, Carbohydrates, Fat, Dietary Fiber, and Sugars.
3. **Multilingual Architecture (English, Tamil, Hindi)**
   - Complete application translation across all 14 pages without page reloads or broken state.
   - Proper Tamil typography powered by Google **Noto Sans Tamil**.
4. **Interactive Portion Size Adjuster**
   - Switch between **Small (0.6x)**, **Medium (1.0x)**, **Large (1.5x)**, **Extra Large (2.0x)**, or enter a **custom weight in grams**.
   - Real-time recalculation of calories and macronutrient ratios.
5. **Neutral Side-by-Side Food Comparison**
   - Compare any two dishes objectively (e.g., Idli vs. Dosa, Pongal vs. Upma).
   - No biased "good vs. bad" declarations; highlights nutritional trade-offs.
6. **User Dashboard & Daily Food Log**
   - Visual nutritional activity charts (Weekly Caloric Activity bar chart and Dietary Category breakdown doughnut chart using Chart.js).
   - Track meals daily without restrictive calorie shaming.
7. **Favorites & History Tracking**
   - Save preferred meals for one-click access.
   - Filter personal scan history by date or dish name with one-click clear options.
8. **Administrative Control Center**
   - Secure admin panel with dedicated authentication (`admin@foodlens.ai` / `admin123`).
   - Add, edit, and delete foods, manage categories, and audit scan statistics.

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3, Font Awesome 6.5, Chart.js 4.4, Noto Sans Tamil & Poppins fonts.
- **Backend**: Python 3.10+, Flask 3.0, Werkzeug 3.0, Python-dotenv.
- **Database**: SQLite 3 with parameterized queries and foreign key constraints.
- **AI Integration**: Modular Vision recognition service (Google Gemini API via REST payload, with graceful fallback).

---

## 📁 Project Architecture

```
FoodLens_AI/
│
├── app.py                      # Application entry point & Blueprint orchestrator
├── config.py                   # Configuration and environment settings
├── requirements.txt            # Python dependencies
├── .env.example                # Template for environment variables
├── README.md                   # Complete documentation
│
├── database/
│   ├── __init__.py
│   ├── db.py                   # Database connection helper & query wrapper
│   ├── schema.sql              # Database schema definition (7 tables)
│   └── seed_data.py            # Initial seed dataset with 48+ Indian/Tamil foods
│
├── services/
│   ├── __init__.py
│   ├── ai_food_recognition.py  # Modular computer vision recognition service
│   ├── nutrition_service.py    # Portion calculation & multilingual search
│   ├── translation_service.py  # Multilingual dictionaries (EN, TA, HI)
│   └── food_comparison.py     # Neutral comparative nutrition engine
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py          # Register, Login, Profile, Language switch
│   ├── home_routes.py          # Homepage, About, Contact
│   ├── food_routes.py          # Scanner, Analyze, Nutrition, Explorer, Log
│   ├── dashboard_routes.py     # User analytics, Chart.js datasets
│   ├── history_routes.py       # Scan history management
│   └── admin_routes.py         # Administrator catalog controls
│
├── templates/
│   ├── base.html               # Master layout with responsive navbar & footer
│   ├── index.html              # Landing page
│   ├── scanner.html            # AI Food Scanner page
│   ├── food_details.html       # Detailed nutrition & portion calculator
│   ├── explorer.html           # Food Explorer with live search & filters
│   ├── tamil_food_library.html # Dedicated Tamil Nadu food library
│   ├── comparison.html         # Side-by-side food comparison tool
│   ├── dashboard.html          # User dashboard with Chart.js analytics
│   ├── history.html            # Image recognition history
│   ├── favorites.html          # Saved user favorites
│   ├── food_log.html           # Daily meal logger
│   ├── login.html              # Sign in page
│   ├── register.html           # User registration
│   ├── profile.html            # Account preferences & deletion
│   ├── about.html              # Project overview
│   ├── contact.html            # Feedback form
│   └── admin/
│       ├── dashboard.html      # Admin overview & system stats
│       ├── food_list.html      # Food catalog table
│       └── food_form.html      # Food creation / modification form
│
├── static/
│   ├── css/
│   │   ├── style.css           # Core styling, color palette & typography
│   │   ├── dashboard.css       # Widgets, chart containers & stats
│   │   └── responsive.css      # Tablet & smartphone media queries
│   ├── js/
│   │   ├── main.js             # Flash alerts, navbar behaviour & toasts
│   │   └── food_scanner.js     # Drag-and-drop, camera, API analysis & portions
│   ├── images/                 # Brand assets
│   └── uploads/                # User uploaded food images
│
└── instance/
    └── foodlens.db             # SQLite database instance
```

---

## ⚙️ Installation & Setup Instructions

### 1. Prerequisites
- Python 3.10, 3.11, 3.12, or 3.14 installed on your system.
- Standard web browser (Chrome, Edge, Firefox, Safari).

### 2. Navigate to Project Directory
```powershell
cd "C:\Users\vignesh\OneDrive\Desktop\FoodLens_AI"
```

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables (Optional)
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
To enable live AI vision recognition, obtain a free API key from [Google AI Studio](https://aistudio.google.com/) and paste it inside `.env`:
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
SECRET_KEY=foodlens-ai-secret-key-2026
FLASK_ENV=development
```
*(Note: If no API key is supplied, the application automatically provides a friendly message and enables full manual search so all features remain 100% usable!)*

### 5. Launch the Application
```powershell
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🔑 Default Credentials

- **Administrator Account**:
  - **Email**: `admin@foodlens.ai`
  - **Password**: `admin123`
  - Access Admin Panel at: `http://127.0.0.1:5000/admin`
- **Register New User**:
  - You can register any regular student or user account from the registration page.

---

## 🧪 Comprehensive Testing Guide

| Module | Verification Step |
|---|---|
| **Landing Page** | Open `http://127.0.0.1:5000`, test hero CTAs, and observe responsive food cards. |
| **Language Switching** | Click **தமிழ்** in the top bar; confirm navigation, buttons, and titles render in Tamil. Click **हिंदी** and confirm Hindi rendering. |
| **Food Scanner** | Visit `/scanner`, upload or drag a food image (e.g. Dosa), click "Analyze Food", verify detection & portion recalculation. |
| **Manual Search** | In `/scanner`, type "Pongal" or "தோசை" into the search box; confirm instant suggestions and selection. |
| **Portion Adjuster** | In `/nutrition/1`, click "Small", "Medium", "Large", or type custom grams; observe real-time nutritional recalculation. |
| **Food Comparison** | Visit `/comparison`, select "Idli" and "Dosa", click "Compare Now"; verify the side-by-side table. |
| **User Authentication** | Register a new user, log in, view dashboard, update preferred language in `/profile`. |
| **Daily Food Log** | On any food page, click "Add to Food Log", navigate to `/food-log`, and review daily totals. |
| **Favorites** | Click the heart icon on any dish; verify it displays on `/favorites`. |
| **Admin Operations** | Log in with `admin@foodlens.ai`, visit `/admin`, add a new regional dish, and verify it appears in `/explorer`. |

---

## 📜 Educational Disclaimer

FoodLens AI is created as a final-year academic project demonstration. Estimated nutritional calculations are based on standard recipe averages and reference tables. Actual nutritional values may vary depending on ingredients, cooking oil, and preparation styles. Consult certified health professionals for medical dietary prescriptions.

