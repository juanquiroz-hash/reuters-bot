import feedparser
from dotenv import load_dotenv
import resend
import os
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.0-flash-lite"
)

resend.api_key = os.getenv("RESEND_API_KEY")

rss_url = "https://rss.nytimes.com/services/xml/rss/nyt/World.xml"

feed = feedparser.parse(rss_url)

news_text = ""

for entry in feed.entries[:10]:
    print(entry.title)

    news_text += f"""
Titulo: {entry.title}

Resumen: {entry.summary}

Link: {entry.link}

"""

prompt = f"""
Eres un editor internacional.

Resume EXACTAMENTE 10 noticias.
No combines noticias.
No omitas noticias.

Cada noticia debe tener:
- Título
- Resumen corto

Noticias:
{news_text}
"""

print("Generando resumen...")

response = model.generate_content(prompt)

report = response.text

print(report)

resend.Emails.send({
    "from": "onboarding@resend.dev",
    "to": "juan.quiroz@lcoral.com",
    "subject": "Morning Executive Briefing",
    "html": f"<pre>{report}</pre>"
})

print("Correo enviado correctamente")