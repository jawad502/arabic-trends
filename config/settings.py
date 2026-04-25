# config/settings.py
# Fill in your actual keys before running

# Claude API Key
# Get it from: https://console.anthropic.com
GEMINI_API_KEY ="AIzaSyCALVrWjBsroEC3P1XkIT-mRuVy7V1eTlQ"

# WordPress credentials
# Your blog URL, username, and an Application Password (not your login password)
# To generate: WordPress Dashboard → Users → Profile → Application Passwords
WP_URL = "https://your-wordpress-site.com"
WP_USERNAME = "your-username"
WP_APP_PASSWORD = "your-application-password"

# Target countries for Google Trends
# Format: (country_code, language_label, geo_code)
COUNTRIES = [
    ("Morocco",       "المغرب",   "MA"),
    ("Egypt",         "مصر",      "EG"),
    ("Saudi Arabia",  "السعودية", "SA"),
    ("Algeria",       "الجزائر",  "DZ"),
]

# How many trending topics to pick per country per run
TOPICS_PER_COUNTRY = 1

# Article language instruction for Claude
ARTICLE_LANGUAGE = "Arabic"
# Blogger email posting
GMAIL_ADDRESS = "amhouchjawad@gmail.com"
GMAIL_APP_PASSWORD = "zlnw kcaq unkx ifex"
BLOGGER_POST_EMAIL = "amhouchjawad.arabictrendsblog2004@blogger.com"