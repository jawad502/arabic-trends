# scripts/generate_article.py
#
# PURPOSE:
# Generates valuable Arabic articles from trending topics.
# Detects if the topic is sport-related and returns structured HTML
# with score cards, goals, cards, and standings for sport topics.
# For non-sport topics, returns a focused news article.
#
# KEY PRINCIPLE:
# The user already knows what the topic is.
# They are searching because something just happened.
# We answer ONE question: "What happened in the last 24 hours?"

import google.genai as genai
import google.genai.types as types
import sys
sys.path.insert(0, '/home/jaw/arabic-trends-blog')
from config.settings import GEMINI_API_KEY


# ── SPORT KEYWORDS ─────────────────────────────────────────────────────────
# If any of these words appear in the topic we treat it as sport
# and use structured HTML format instead of plain text
# ─────────────────────────────────────────────────────────────────────────
SPORT_KEYWORDS = [
    'ضد', 'مباراة', 'كرة', 'فريق', 'دوري', 'كأس', 'بطولة', 'هدف',
    'لاعب', 'مدرب', 'ملعب', 'نتيجة', 'بوتولا', 'ريال', 'برشلونة',
    'ليفربول', 'مانشستر', 'باريس', 'يوفنتوس', 'ميلان', 'الرجاء',
    'الوداد', 'الأهلي', 'الزمالك', 'الهلال', 'النصر', 'الاتحاد',
    'vs', 'fc', 'united', 'city', 'atletico', 'inter', 'chelsea',
    'arsenal', 'tottenham', 'league', 'cup', 'match', 'score',
    'goal', 'football', 'soccer', 'basketball', 'nba', 'botola',
]


def is_sport_topic(topic: str) -> bool:
    """Returns True if the topic is sport-related."""
    topic_lower = topic.lower()
    return any(keyword in topic_lower for keyword in SPORT_KEYWORDS)


def generate_arabic_article(topic: str, country: str, country_arabic: str) -> dict:
    """
    Generates a valuable Arabic article from a trending topic.
    Sport topics get structured HTML with score cards and tables.
    Other topics get a focused news article.
    """
    client = genai.Client(api_key=GEMINI_API_KEY)
    sport = is_sport_topic(topic)

    print(f"  Topic type: {'SPORT' if sport else 'NEWS'}")
    print(f"  Generating for: {topic}...")

    prompt = _build_sport_prompt(topic, country_arabic) if sport else _build_news_prompt(topic, country_arabic)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())],
            temperature=0.5,
        )
    )

    raw = response.text
    title = ""
    excerpt = ""
    content = ""
    content_started = False

    for line in raw.split("\n"):
        if line.startswith("TITLE:"):
            title = line.replace("TITLE:", "").strip()
        elif line.startswith("EXCERPT:"):
            excerpt = line.replace("EXCERPT:", "").strip()
        elif line.startswith("CONTENT:"):
            content_started = True
        elif content_started:
            content += line + "\n"

    if not title:   title = topic
    if not excerpt: excerpt = f"آخر أخبار {topic}"
    if not content.strip(): content = f"<p>{raw}</p>"

    return {
        "title":          title.strip(),
        "excerpt":        excerpt.strip(),
        "content":        content.strip(),
        "topic":          topic,
        "country":        country,
        "country_arabic": country_arabic,
        "is_sport":       sport
    }


def _build_sport_prompt(topic: str, country_arabic: str) -> str:
    return f"""
أنت صحفي رياضي عربي محترف.

الموضوع الرائج الآن في {country_arabic}: "{topic}"

أولاً — ابحث في الإنترنت عن آخر المعلومات المتعلقة بهذه المباراة أو الحدث الرياضي.

ثانياً — اكتب الرد بالتنسيق التالي بالضبط:

TITLE: [عنوان يذكر النتيجة أو الحدث الرئيسي]
EXCERPT: [جملة واحدة تلخص ما حدث]
CONTENT:
[ضع هنا HTML فقط]

هيكل HTML المطلوب:

1. بطاقة النتيجة:
<div class="match-card">
  <div class="match-meta">اسم البطولة · الجولة · التاريخ</div>
  <div class="match-teams">
    <div class="team">
      <div class="team-name">الفريق الأول</div>
      <div class="team-score">X</div>
    </div>
    <div class="match-vs">-</div>
    <div class="team team-away">
      <div class="team-name">الفريق الثاني</div>
      <div class="team-score">X</div>
    </div>
  </div>
  <div class="match-status">انتهت المباراة</div>
</div>

2. الأهداف:
<div class="section-title">⚽ الأهداف</div>
<div class="goals-list">
  <div class="goal-item">
    <span class="goal-minute">23'</span>
    <span class="goal-player">اسم اللاعب</span>
    <span class="goal-team">اسم الفريق</span>
  </div>
</div>

3. البطاقات (فقط إذا وجدت):
<div class="section-title">🟨 البطاقات</div>
<div class="cards-list">
  <div class="card-item yellow-card">
    <span class="card-minute">45'</span>
    <span class="card-player">اسم اللاعب</span>
    <span class="card-team">اسم الفريق</span>
  </div>
</div>

4. ترتيب الجدول:
<div class="section-title">📊 ترتيب الجدول</div>
<table class="standings-table">
  <thead><tr><th>#</th><th>الفريق</th><th>ل</th><th>ف</th><th>ت</th><th>خ</th><th>ن</th></tr></thead>
  <tbody>
    <tr class="highlight-row"><td>1</td><td>الفريق</td><td>20</td><td>15</td><td>3</td><td>2</td><td>48</td></tr>
  </tbody>
</table>

5. ملخص:
<div class="article-summary">
  <p>فقرتان فقط — ما حدث في المباراة — لا تاريخ ولا خلفية</p>
</div>

قواعد مهمة:
- إذا انتهت المباراة اذكر النتيجة الحقيقية
- إذا لم تبدأ اذكر الموعد والتشكيلة المتوقعة
- لا تخترع أرقاماً — إذا لم تجد المعلومة اكتب "غير متوفر"
"""


def _build_news_prompt(topic: str, country_arabic: str) -> str:
    return f"""
أنت صحفي عربي محترف متخصص في الأخبار العاجلة.

الموضوع الرائج الآن في {country_arabic}: "{topic}"

ابحث في الإنترنت عن آخر الأخبار خلال الـ 24 ساعة الماضية ثم اكتب:

TITLE: [عنوان يخبر بما حدث اليوم تحديداً]
EXCERPT: [جملة واحدة تلخص الخبر]
CONTENT:
<div class="article-summary">
  <p>[ما حدث بالضبط — من، ماذا، متى، أين]</p>
  <p>[ردود الفعل أو التداعيات الفورية]</p>
  <p>[لماذا يهم هذا الخبر القارئ]</p>
</div>

قواعد: ابدأ بما حدث مباشرة — لا خلفية — لا جمل فضفاضة
"""


if __name__ == "__main__":
    print("Testing SPORT topic...")
    result = generate_arabic_article("ريال مدريد ضد برشلونة", "Morocco", "المغرب")
    print(f"Title: {result['title']}")
    print(f"Content preview:\n{result['content'][:600]}")