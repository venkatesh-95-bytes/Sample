# -*- coding: utf-8 -*-
"""
Centralized Multilingual Translation Service for FoodLens AI.
Supports English (en), Tamil (ta), and Hindi (hi).
"""

TRANSLATIONS = {
    'en': {
        # General & App Branding
        'app_name': 'FoodLens AI',
        'tagline': 'See Your Food. Understand Its Nutrition.',
        'hero_title': "Discover What's on Your Plate",
        'hero_subtitle': 'Explore food nutrition through intelligent image recognition. Discover Indian and Tamil foods, understand their nutrients, and explore food information in your own language.',
        'btn_scan': 'Scan Your Food',
        'btn_explore': 'Explore Food Library',
        'btn_compare': 'Compare Foods',
        'btn_learn_more': 'Learn More',
        'disclaimer_short': 'Nutrition values are estimates for educational purposes.',
        'nutrition_disclaimer': 'Nutrition values are estimates. Actual values may vary based on ingredients, preparation method, oil, recipe, and serving size.',

        # Navigation
        'nav_home': 'Home',
        'nav_scanner': 'Food Scanner',
        'nav_explore': 'Explore Foods',
        'nav_tamil': 'Tamil Foods',
        'nav_compare': 'Compare Foods',
        'nav_dashboard': 'My Dashboard',
        'nav_history': 'Food History',
        'nav_favorites': 'Favorites',
        'nav_food_log': 'Daily Food Log',
        'nav_profile': 'Profile',
        'nav_admin': 'Admin Panel',
        'nav_login': 'Login',
        'nav_register': 'Register',
        'nav_logout': 'Logout',

        # Scanner Page
        'upload_title': 'AI Food Image Recognition',
        'upload_instruction': 'Drag and drop your food photo here, or click to browse',
        'upload_formats': 'Supported formats: JPG, JPEG, PNG, WEBP (Max 10MB)',
        'btn_browse': 'Choose Image',
        'btn_camera': 'Use Camera',
        'btn_analyze': 'Analyze Food',
        'btn_clear': 'Remove Image',
        'analyzing_title': 'Analyzing Food Image with AI...',
        'analyzing_desc': 'Our vision model is inspecting your plate, identifying items, and fetching precise nutritional estimates.',
        'detected_food': 'Detected Food',
        'confidence_score': 'Detection Confidence',
        'alternative_matches': 'Alternative / Related Foods',
        'manual_search_title': 'Or Search Food Manually',
        'search_placeholder': 'Search foods in English, தமிழ் or हिंदी...',
        'not_food_alert': 'No food items were detected in the uploaded image. Please try a clearer food photo.',

        # Nutrition Card Labels
        'nutrition_title': 'Estimated Nutrition Facts',
        'calories': 'Calories',
        'protein': 'Protein',
        'carbohydrates': 'Carbohydrates',
        'fat': 'Fat',
        'fiber': 'Dietary Fiber',
        'sugar': 'Sugars',
        'serving_size': 'Serving Size',
        'serving_portion': 'Portion Size',
        'portion_small': 'Small (0.6x)',
        'portion_medium': 'Medium (1.0x)',
        'portion_large': 'Large (1.5x)',
        'portion_xlarge': 'Extra Large (2.0x)',
        'custom_weight_g': 'Custom Weight (grams)',
        'apply_weight': 'Apply',
        'ingredients': 'Ingredients',
        'food_category': 'Category',
        'dietary_badge_veg': 'Vegetarian',
        'dietary_badge_nonveg': 'Non-Vegetarian',
        'btn_add_fav': 'Add to Favorites',
        'btn_remove_fav': 'Remove from Favorites',
        'btn_add_log': 'Add to Today Log',
        'btn_view_details': 'View Nutrition Details',

        # Food Explorer & Tamil Library
        'explorer_title': 'Indian & Tamil Food Explorer',
        'explorer_subtitle': 'Browse extensive nutritional records of traditional breakfast, rice dishes, snacks, and millets.',
        'all_categories': 'All Categories',
        'filter_all': 'All Foods',
        'filter_veg': 'Vegetarian Only',
        'filter_nonveg': 'Non-Vegetarian Only',
        'tamil_library_title': 'Tamil Traditional Food Library',
        'tamil_library_subtitle': 'Celebrating authentic Tamil Nadu culinary heritage: Millets, Keerai, Kootu, Kali, and Poriyal.',
        'no_results_found': 'No matching foods found. Try adjusting your search query.',

        # Food Comparison
        'compare_title': 'Side-by-Side Food Comparison',
        'compare_subtitle': 'Compare nutritional values between two Indian dishes to make informed dietary decisions.',
        'select_first_food': 'Select Food A',
        'select_second_food': 'Select Food B',
        'compare_action': 'Compare Now',
        'comparison_neutral_note': 'Values are presented objectively per serving. Different foods serve different nutritional requirements.',

        # Dashboard & Logs
        'dashboard_title': 'Nutrition Dashboard',
        'dashboard_welcome': 'Welcome back',
        'stat_total_scans': 'Total Scans',
        'stat_favorites': 'Saved Favorites',
        'stat_daily_calories': "Today's Calories",
        'stat_logged_items': 'Logged Meals',
        'recent_scans': 'Recent Food Analyses',
        'weekly_activity': 'Weekly Nutritional Activity',
        'category_distribution': 'Dietary Category Breakdown',
        'empty_dashboard_msg': 'You have not scanned any food yet. Take your first photo to unlock your personal nutrition dashboard!',
        'log_date_select': 'Select Log Date',
        'daily_total': 'Daily Total',

        # History & Favorites
        'history_title': 'Your Food Recognition History',
        'history_empty': 'No food scans recorded yet.',
        'btn_clear_history': 'Clear All History',
        'btn_delete': 'Delete',
        'confirm_delete': 'Are you sure you want to delete this record?',
        'favorites_title': 'My Favorite Foods',
        'favorites_empty': 'No favorite foods saved yet. Click the heart icon on any food to save it here!',

        # User Authentication & Profile
        'login_title': 'Sign In to FoodLens AI',
        'register_title': 'Create a FoodLens AI Account',
        'name_label': 'Full Name',
        'email_label': 'Email Address',
        'password_label': 'Password',
        'confirm_password_label': 'Confirm Password',
        'preferred_language_label': 'Preferred Language',
        'btn_submit_login': 'Sign In',
        'btn_submit_register': 'Create Account',
        'profile_title': 'User Profile & Settings',
        'profile_update_btn': 'Update Profile',
        'change_password_title': 'Change Password',
        'danger_zone': 'Danger Zone',
        'btn_delete_account': 'Delete My Account',

        # Admin Panel
        'admin_title': 'FoodLens AI Administration',
        'admin_overview': 'Database & System Overview',
        'btn_add_new_food': 'Add New Food',
        'manage_food_catalog': 'Manage Food Catalog',
        'edit_food_item': 'Edit Food Details',
        'food_id': 'Food ID',

        # Footer & Static
        'footer_about_title': 'About FoodLens AI',
        'footer_about_desc': 'An intelligent, multilingual food recognition platform bringing nutritional clarity to Indian and Tamil Nadu cuisine.',
        'footer_quick_links': 'Navigation Links',
        'footer_contact_info': 'Academic Demonstration',
        'footer_copyright': '© 2026 FoodLens AI. All rights reserved.',
        'about_page_title': 'About the FoodLens AI Project',
        'contact_page_title': 'Feedback & Contact',
        'btn_send_feedback': 'Submit Feedback'
    },

    'ta': {
        # General & App Branding
        'app_name': 'ஃபுட்லென்ஸ் AI',
        'tagline': 'உங்கள் உணவை பாருங்கள். ஊட்டச்சத்தை புரிந்து கொள்ளுங்கள்.',
        'hero_title': 'உங்கள் தட்டில் என்ன இருக்கிறது என்று அறியுங்கள்',
        'hero_subtitle': 'செயற்கை நுண்ணறிவு படம் கண்டறிதல் மூலம் உணவு ஊட்டச்சத்தை ஆராயுங்கள். தமிழ் மற்றும் இந்திய உணவுகளை கண்டறிந்து, உங்கள் தாய்மொழியில் ஊட்டச்சத்து விவரங்களை பெறுங்கள்.',
        'btn_scan': 'உணவை ஸ்கேன் செய்யுங்கள்',
        'btn_explore': 'உணவு நூலகம்',
        'btn_compare': 'உணவுகளை ஒப்பிடுங்கள்',
        'btn_learn_more': 'மேலும் அறிய',
        'disclaimer_short': 'ஊட்டச்சத்து மதிப்புகள் கல்வி நோக்கங்களுக்கான மதிப்பீடுகள்.',
        'nutrition_disclaimer': 'ஊட்டச்சத்து மதிப்புகள் மதிப்பீடுகள் மட்டுமே. பொருட்கள், தயாரிக்கும் முறை, சமையல் எண்ணெய் மற்றும் பரிமாறும் அளவு ஆகியவற்றைப் பொறுத்து உண்மையான மதிப்புகள் மாறுபடலாம்.',

        # Navigation
        'nav_home': 'முகப்பு',
        'nav_scanner': 'உணவு ஸ்கேனர்',
        'nav_explore': 'உணவுகளை ஆராயுங்கள்',
        'nav_tamil': 'தமிழ் உணவுகள்',
        'nav_compare': 'உணவு ஒப்பீடு',
        'nav_dashboard': 'என் டாஷ்போர்டு',
        'nav_history': 'உணவு வரலாறு',
        'nav_favorites': 'பிடித்தவை',
        'nav_food_log': 'தினசரி உணவு பதிவேடு',
        'nav_profile': 'சுயவிவரம்',
        'nav_admin': 'நிர்வாக பலகம்',
        'nav_login': 'உள்நுழைக',
        'nav_register': 'பதிவு செய்க',
        'nav_logout': 'வெளியேறு',

        # Scanner Page
        'upload_title': 'AI உணவு படம் கண்டறிதல்',
        'upload_instruction': 'உங்கள் உணவு புகைப்படத்தை இங்கே இழுத்து விடுங்கள் அல்லது உலாவுக',
        'upload_formats': 'ஆதரிக்கப்படும் வடிவங்கள்: JPG, JPEG, PNG, WEBP (அதிகபட்சம் 10MB)',
        'btn_browse': 'படத்தை தேர்வு செய்க',
        'btn_camera': 'கேமரா பயன்படுத்துக',
        'btn_analyze': 'உணவை பகுப்பாய்வு செய்க',
        'btn_clear': 'படத்தை நீக்குக',
        'analyzing_title': 'AI உணவை பகுப்பாய்வு செய்கிறது...',
        'analyzing_desc': 'எங்கள் கணினி பார்வை மாதிரி உங்கள் உணவை ஆய்வு செய்து சரியான ஊட்டச்சத்து மதிப்புகளை கணக்கிடுகிறது.',
        'detected_food': 'கண்டறியப்பட்ட உணவு',
        'confidence_score': 'நம்பகத்தன்மை அளவு',
        'alternative_matches': 'மாற்று / தொடர்புடைய உணவுகள்',
        'manual_search_title': 'அல்லது உணவை கைமுறையாக தேடுங்கள்',
        'search_placeholder': 'உணவை தமிழ், ஆங்கிலம் அல்லது இந்தியில் தேடுங்கள்...',
        'not_food_alert': 'பதிவேற்றப்பட்ட படத்தில் எந்த உணவும் காணப்படவில்லை. தெளிவான உணவு புகைப்படத்தை முயற்சிக்கவும்.',

        # Nutrition Card Labels
        'nutrition_title': 'ஊட்டச்சத்து மதிப்பீடுகள்',
        'calories': 'கலோரிகள்',
        'protein': 'புரதச்சத்து',
        'carbohydrates': 'கார்போஹைட்ரேட்',
        'fat': 'கொழுப்புச்சத்து',
        'fiber': 'நார்ச்சத்து',
        'sugar': 'சர்க்கரை',
        'serving_size': 'பரிமாறும் அளவு',
        'serving_portion': 'பங்கு அளவு',
        'portion_small': 'சிறியது (0.6x)',
        'portion_medium': 'நடுத்தரம் (1.0x)',
        'portion_large': 'பெரியது (1.5x)',
        'portion_xlarge': 'மிகப் பெரியது (2.0x)',
        'custom_weight_g': 'தனிப்பயன் எடை (கிராம்)',
        'apply_weight': 'பயன்படுத்து',
        'ingredients': 'தேவையான பொருட்கள்',
        'food_category': 'உணவு வகை',
        'dietary_badge_veg': 'சைவம்',
        'dietary_badge_nonveg': 'அசைவம்',
        'btn_add_fav': 'பிடித்தவற்றில் சேர்',
        'btn_remove_fav': 'பிடித்தவற்றிலிருந்து நீக்கு',
        'btn_add_log': 'இன்றைய பதிவில் சேர்',
        'btn_view_details': 'முழு ஊட்டச்சத்து விவரங்கள்',

        # Food Explorer & Tamil Library
        'explorer_title': 'தமிழ் மற்றும் இந்திய உணவு உலகம்',
        'explorer_subtitle': 'பாரம்பரிய காலை உணவுகள், சாத வகைகள், தின்பண்டங்கள் மற்றும் சிறுதானியங்களின் ஊட்டச்சத்து விவரங்களை அறியுங்கள்.',
        'all_categories': 'அனைத்து பிரிவுகள்',
        'filter_all': 'அனைத்து உணவுகள்',
        'filter_veg': 'சைவ உணவுகள் மட்டும்',
        'filter_nonveg': 'அசைவ உணவுகள் மட்டும்',
        'tamil_library_title': 'பாரம்பரிய தமிழ் உணவு நூலகம்',
        'tamil_library_subtitle': 'தமிழ்நாட்டின் பாரம்பரிய உணவு கலாச்சாரம்: சிறுதானியங்கள், கீரைகள், கூட்டுகள், களி மற்றும் பொரியல்.',
        'no_results_found': 'பொருத்தமான உணவுகள் எதுவும் கிடைக்கவில்லை. வேறு தேடல் சொல்லை முயற்சிக்கவும்.',

        # Food Comparison
        'compare_title': 'உணவு ஒப்பீடு ஆய்வு',
        'compare_subtitle': 'இரண்டு பாரம்பரிய உணவுகளின் ஊட்டச்சத்துக்களை ஒப்பிட்டு ஆரோக்கியமான முடிவை எடுங்கள்.',
        'select_first_food': 'உணவு A தேர்ந்தெடுக்கவும்',
        'select_second_food': 'உணவு B தேர்ந்தெடுக்கவும்',
        'compare_action': 'இப்போது ஒப்பிடுங்கள்',
        'comparison_neutral_note': 'ஊட்டச்சத்து விவரங்கள் நடுநிலையாக காட்டப்பட்டுள்ளன. ஒவ்வொரு உணவுக்கும் தனித்தனி ஊட்டச்சத்து நன்மைகள் உள்ளன.',

        # Dashboard & Logs
        'dashboard_title': 'ஊட்டச்சத்து டாஷ்போர்டு',
        'dashboard_welcome': 'மீண்டும் வருக',
        'stat_total_scans': 'மொத்த ஸ்கேன்கள்',
        'stat_favorites': 'சேமித்த பிடித்தவை',
        'stat_daily_calories': 'இன்றைய கலோரிகள்',
        'stat_logged_items': 'பதிவு செய்த உணவுகள்',
        'recent_scans': 'சமீபத்திய உணவு ஆய்வுகள்',
        'weekly_activity': 'வாராந்திர ஊட்டச்சத்து செயல்பாடு',
        'category_distribution': 'உணவு வகை விநியோகம்',
        'empty_dashboard_msg': 'நீங்கள் இதுவரை எந்த உணவையும் ஸ்கேன் செய்யவில்லை. உங்கள் முதல் உணவை ஸ்கேன் செய்து தொடங்குங்கள்!',
        'log_date_select': 'பதிவு தேதியை தேர்வு செய்க',
        'daily_total': 'இன்றைய மொத்தம்',

        # History & Favorites
        'history_title': 'உங்கள் உணவு ஸ்கேன் வரலாறு',
        'history_empty': 'உணவு வரலாறு எதுவும் இன்னும் இல்லை.',
        'btn_clear_history': 'வரலாற்றை முழுமையாக அழி',
        'btn_delete': 'நீக்கு',
        'confirm_delete': 'இப்பதிவை நிச்சயமாக நீக்க விரும்புகிறீர்களா?',
        'favorites_title': 'என் விருப்பமான உணவுகள்',
        'favorites_empty': 'பிடித்த உணவுகள் எதுவும் சேமிக்கப்படவில்லை.',

        # User Authentication & Profile
        'login_title': 'ஃபுட்லென்ஸ் AI-ல் உள்நுழையவும்',
        'register_title': 'புதிய கணக்கை உருவாக்கவும்',
        'name_label': 'முழு பெயர்',
        'email_label': 'மின்னஞ்சல் முகவரி',
        'password_label': 'கடவுச்சொல்',
        'confirm_password_label': 'கடவுச்சொல்லை உறுதி செய்க',
        'preferred_language_label': 'விருப்பமான மொழி',
        'btn_submit_login': 'உள்நுழைக',
        'btn_submit_register': 'பதிவு செய்க',
        'profile_title': 'சுயவிவரம் மற்றும் அமைப்புகள்',
        'profile_update_btn': 'விவரங்களை புதுப்பிக்கவும்',
        'change_password_title': 'கடவுச்சொல்லை மாற்றவும்',
        'danger_zone': 'முக்கிய எச்சரிக்கை பகுதி',
        'btn_delete_account': 'என் கணக்கை நிரந்தரமாக நீக்கு',

        # Admin Panel
        'admin_title': 'நிர்வாக கட்டுப்பாட்டு பலகம்',
        'admin_overview': 'தரவுத்தளம் மற்றும் கணினி கண்ணோட்டம்',
        'btn_add_new_food': 'புதிய உணவு சேர்க்க',
        'manage_food_catalog': 'உணவு பட்டியலை நிர்வகிக்க',
        'edit_food_item': 'உணவு விவரங்களை திருத்துக',
        'food_id': 'உணவு எண்',

        # Footer & Static
        'footer_about_title': 'ஃபுட்லென்ஸ் AI பற்றி',
        'footer_about_desc': 'தமிழ் மற்றும் இந்திய உணவுகளுக்கான சிறந்த நுண்ணறிவு உணவு அங்கீகாரம் மற்றும் ஊட்டச்சத்து வழிகாட்டி.',
        'footer_quick_links': 'விரைவு இணைப்புகள்',
        'footer_contact_info': 'கல்லூரி இறுதி ஆண்டு திட்டம்',
        'footer_copyright': '© 2026 ஃபுட்லென்ஸ் AI. அனைத்து உரிமைகளும் பாதுகாக்கப்பட்டவை.',
        'about_page_title': 'ஃபுட்லென்ஸ் AI திட்டம் பற்றி',
        'contact_page_title': 'தொடர்பு மற்றும் கருத்துக்கள்',
        'btn_send_feedback': 'கருத்தை சமர்ப்பிக்க'
    },

    'hi': {
        # General & App Branding
        'app_name': 'फ़ूडलेंस AI',
        'tagline': 'अपना भोजन देखें। इसका पोषण समझें।',
        'hero_title': 'जानें आपकी थाली में क्या है',
        'hero_subtitle': 'इंटेलिजेंट इमेज रिकग्निशन के माध्यम से खाद्य पोषण की खोज करें। भारतीय और तमिल व्यंजनों को पहचानें और अपनी भाषा में पोषण विवरण समझें।',
        'btn_scan': 'भोजन स्कैन करें',
        'btn_explore': 'खाद्य पुस्तकालय',
        'btn_compare': 'व्यंजनों की तुलना करें',
        'btn_learn_more': 'और जानें',
        'disclaimer_short': 'पोषण मूल्य शैक्षिक उद्देश्यों के लिए अनुमान हैं।',
        'nutrition_disclaimer': 'पोषण मूल्य अनुमानित हैं। वास्तविक मूल्य सामग्री, पकाने की विधि, तेल, नुस्खा और परोसने के आकार के आधार पर भिन्न हो सकते हैं।',

        # Navigation
        'nav_home': 'होम',
        'nav_scanner': 'फ़ूड स्कैनर',
        'nav_explore': 'खाना खोजें',
        'nav_tamil': 'तमिल भोजन',
        'nav_compare': 'भोजन तुलना',
        'nav_dashboard': 'मेरा डैशबोर्ड',
        'nav_history': 'भोजन इतिहास',
        'nav_favorites': 'पसंदीदा',
        'nav_food_log': 'दैनिक फ़ूड लॉग',
        'nav_profile': 'प्रोफ़ाइल',
        'nav_admin': 'व्यवस्थापक पैनल',
        'nav_login': 'लॉगिन',
        'nav_register': 'पंजीकरण',
        'nav_logout': 'लॉगआउट',

        # Scanner Page
        'upload_title': 'AI भोजन छवि पहचान',
        'upload_instruction': 'अपनी भोजन की तस्वीर यहाँ खींचें और छोड़ें या ब्राउज़ करें',
        'upload_formats': 'समर्थित प्रारूप: JPG, JPEG, PNG, WEBP (अधिकतम 10MB)',
        'btn_browse': 'तस्वीर चुनें',
        'btn_camera': 'कैमरा खोलें',
        'btn_analyze': 'भोजन का विश्लेषण करें',
        'btn_clear': 'तस्वीर हटाएं',
        'analyzing_title': 'AI भोजन की जांच कर रहा है...',
        'analyzing_desc': 'हमारा विज़न मॉडल आपकी थाली की जांच कर रहा है और सटीक पोषण का अनुमान लगा रहा है।',
        'detected_food': 'पहचाना गया भोजन',
        'confidence_score': 'पहचान विश्वास स्तर',
        'alternative_matches': 'वैकल्पिक / संबंधित भोजन',
        'manual_search_title': 'या भोजन को मैन्युअल रूप से खोजें',
        'search_placeholder': 'अंग्रेजी, तमिल या हिंदी में भोजन खोजें...',
        'not_food_alert': 'अपलोड की गई तस्वीर में भोजन नहीं मिला। कृपया स्पष्ट भोजन तस्वीर अपलोड करें।',

        # Nutrition Card Labels
        'nutrition_title': 'अनुमानित पोषण विवरण',
        'calories': 'कैलोरी',
        'protein': 'प्रोटीन',
        'carbohydrates': 'कार्बोहाइड्रेट',
        'fat': 'वसा',
        'fiber': 'आहार फाइबर',
        'sugar': 'शर्करा (चीनी)',
        'serving_size': 'परोसने का आकार',
        'serving_portion': 'हिस्सा आकार',
        'portion_small': 'छोटा (0.6x)',
        'portion_medium': 'मध्यम (1.0x)',
        'portion_large': 'बड़ा (1.5x)',
        'portion_xlarge': 'अतिरिक्त बड़ा (2.0x)',
        'custom_weight_g': 'कस्टम वजन (ग्राम)',
        'apply_weight': 'लागू करें',
        'ingredients': 'सामग्री',
        'food_category': 'श्रेणी',
        'dietary_badge_veg': 'शाकाहारी',
        'dietary_badge_nonveg': 'मांसाहारी',
        'btn_add_fav': 'पसंदीदा में जोड़ें',
        'btn_remove_fav': 'पसंदीदा से हटाएं',
        'btn_add_log': 'आज के लॉग में जोड़ें',
        'btn_view_details': 'पूर्ण पोषण विवरण देखें',

        # Food Explorer & Tamil Library
        'explorer_title': 'भारतीय और तमिल भोजन एक्सप्लोरर',
        'explorer_subtitle': 'पारंपरिक नाश्ता, चावल के व्यंजन, नाश्ते और मिलेट्स के विस्तृत पोषण आंकड़े देखें।',
        'all_categories': 'सभी श्रेणियां',
        'filter_all': 'सभी भोजन',
        'filter_veg': 'केवल शाकाहारी',
        'filter_nonveg': 'केवल मांसाहारी',
        'tamil_library_title': 'तमिल पारंपरिक खाद्य पुस्तकालय',
        'tamil_library_subtitle': 'तमिलनाडु की प्रामाणिक पाक विरासत: मिलेट्स, कीराई, कूटू, कली और पोरियल।',
        'no_results_found': 'कोई मेल खाता भोजन नहीं मिला। कृपया दूसरा शब्द खोजें।',

        # Food Comparison
        'compare_title': 'भोजन की सीधी तुलना',
        'compare_subtitle': 'स्वस्थ आहार निर्णय लेने के लिए दो व्यंजनों के पोषण मूल्यों की तुलना करें।',
        'select_first_food': 'भोजन A चुनें',
        'select_second_food': 'भोजन B चुनें',
        'compare_action': 'तुलना करें',
        'comparison_neutral_note': 'पोषण मूल्य निष्पक्ष रूप से प्रदर्शित किए गए हैं। प्रत्येक व्यंजन की अपनी पौष्टिकता होती है।',

        # Dashboard & Logs
        'dashboard_title': 'पोषण डैशबोर्ड',
        'dashboard_welcome': 'वापस स्वागत है',
        'stat_total_scans': 'कुल स्कैन',
        'stat_favorites': 'सहेजे गए पसंदीदा',
        'stat_daily_calories': 'आज की कैलोरी',
        'stat_logged_items': 'दर्ज किए गए भोजन',
        'recent_scans': 'हालिया स्कैन इतिहास',
        'weekly_activity': 'साप्ताहिक पोषण गतिविधि',
        'category_distribution': 'आहार श्रेणी वितरण',
        'empty_dashboard_msg': 'आपने अभी तक कोई भोजन स्कैन नहीं किया है। अपना पहला भोजन स्कैन करके शुरुआत करें!',
        'log_date_select': 'तारीख चुनें',
        'daily_total': 'दैनिक कुल',

        # History & Favorites
        'history_title': 'आपका भोजन इतिहास',
        'history_empty': 'कोई भोजन इतिहास दर्ज नहीं है।',
        'btn_clear_history': 'पूरा इतिहास साफ करें',
        'btn_delete': 'हटाएं',
        'confirm_delete': 'क्या आप वाकई इस रिकॉर्ड को हटाना चाहते हैं?',
        'favorites_title': 'मेरे पसंदीदा व्यंजन',
        'favorites_empty': 'कोई पसंदीदा भोजन सहेजा नहीं गया है।',

        # User Authentication & Profile
        'login_title': 'FoodLens AI में साइन इन करें',
        'register_title': 'नया खाता बनाएं',
        'name_label': 'पूरा नाम',
        'email_label': 'ईमेल पता',
        'password_label': 'पासवर्ड',
        'confirm_password_label': 'पासवर्ड की पुष्टि करें',
        'preferred_language_label': 'पसंदीदा भाषा',
        'btn_submit_login': 'साइन इन करें',
        'btn_submit_register': 'खाता बनाएं',
        'profile_title': 'उपयोगकर्ता प्रोफ़ाइल और सेटिंग्स',
        'profile_update_btn': 'प्रोफ़ाइल अपडेट करें',
        'change_password_title': 'पासवर्ड बदलें',
        'danger_zone': 'महत्वपूर्ण क्षेत्र',
        'btn_delete_account': 'खाता स्थायी रूप से हटाएं',

        # Admin Panel
        'admin_title': 'व्यवस्थापक नियंत्रण कक्ष',
        'admin_overview': 'डेटाबेस और सिस्टम अवलोकन',
        'btn_add_new_food': 'नया भोजन जोड़ें',
        'manage_food_catalog': 'खाद्य सूची प्रबंधित करें',
        'edit_food_item': 'भोजन विवरण संपादित करें',
        'food_id': 'भोजन आईडी',

        # Footer & Static
        'footer_about_title': 'FoodLens AI के बारे में',
        'footer_about_desc': 'भारतीय और तमिल व्यंजनों के लिए एक बुद्धिमान, बहुभाषी खाद्य पहचान और पोषण गाइड।',
        'footer_quick_links': 'त्वरित लिंक',
        'footer_contact_info': 'अकादमिक प्रदर्शन परियोजना',
        'footer_copyright': '© 2026 FoodLens AI. सर्वाधिकार सुरक्षित।',
        'about_page_title': 'FoodLens AI परियोजना के बारे में',
        'contact_page_title': 'प्रतिक्रिया और संपर्क',
        'btn_send_feedback': 'प्रतिक्रिया भेजें'
    }
}

def get_translations(lang='en'):
    """Return dictionary of strings for the given language."""
    if not lang or lang not in TRANSLATIONS:
        lang = 'en'
    return TRANSLATIONS[lang]

def t(key, lang='en'):
    """Lookup a single translation key with fallback to English and key name."""
    strings = get_translations(lang)
    return strings.get(key, TRANSLATIONS['en'].get(key, key))

