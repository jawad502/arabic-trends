# scripts/post_article.py
# Posts article to Blogger via email

import smtplib
import os
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
sys.path.insert(0, '/home/jaw/arabic-trends-blog')
from config.settings import GMAIL_ADDRESS, GMAIL_APP_PASSWORD, BLOGGER_POST_EMAIL


def post_to_blogger(article: dict) -> dict:
    """
    Sends the article as an email to the secret Blogger posting address.
    Blogger will automatically publish it as a new post.
    """
    print(f"  Sending to Blogger: {article['title'][:50]}...")

    msg = MIMEMultipart('alternative')
    msg['Subject'] = article['title']
    msg['From'] = GMAIL_ADDRESS
    msg['To'] = BLOGGER_POST_EMAIL

    # Send content as HTML so Arabic renders correctly
    html_content = f"""
<html>
<body dir="rtl" style="font-family: Arial, sans-serif; font-size: 16px;">
<p>{article['excerpt']}</p>
<br>
{article['content'].replace(chr(10), '<br>')}
<br>
<p style="color: #888; font-size: 12px;">موضوع رائج في {article['country_arabic']} | {article['topic']}</p>
</body>
</html>
"""

    msg.attach(MIMEText(html_content, 'html', 'utf-8'))

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
            server.sendmail(GMAIL_ADDRESS, BLOGGER_POST_EMAIL, msg.as_string())
        print(f"  ✓ Posted to Blogger successfully")
        return {"success": True}
    except Exception as e:
        print(f"  ✗ Failed: {e}")
        return {"success": False, "error": str(e)}


def save_article_locally(article: dict, output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    safe_topic = article["topic"].replace(" ", "_").replace("/", "-")[:40]
    filename = f"{output_dir}/{article['country']}_{safe_topic}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"TITLE: {article['title']}\n\n")
        f.write(f"EXCERPT: {article['excerpt']}\n\n")
        f.write(f"CONTENT:\n{article['content']}\n")
    print(f"  ✓ Saved locally: {filename}")
    return filename