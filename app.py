from flask import Flask, request, jsonify
from api_check import validate_api_key, check_gemini_api_key
from request_ki_limit import limit
from dotenv import load_dotenv
from ai_work import analyze_sector_news, summarize_news
from new_scrap import scrape_website
import asyncio
from flask_cors import CORS
from flask import Response

load_dotenv()


check_gemini_api_key() # check karega api chal bi rahi h nahi

app = Flask(__name__)
CORS(app)

@app.route("/analyze/<sector>") 
def analyze(sector):

    # check API key
    if not validate_api_key(request):
        return jsonify({"error": "Unauthorized"}), 401  # ye validate karlega
    
    api_key = request.headers.get("X-API-KEY")

    # rate limiting check karega
    if limit(api_key):
        return jsonify({"error": "Too many requests, slow down"}), 429  
     #Scrape news for this sector
    news_list = scrape_website(sector)

    if not news_list:
        return jsonify({"error": "No news found"}), 404

    # Run async functions concurrently
    
    summary = summarize_news(news_list)
    analysis = analyze_sector_news(sector, news_list)
    markdown_report = build_markdown_report(sector, news_list, summary, analysis)

    

    
    return Response(markdown_report, mimetype="text/markdown")

@app.route("/")
def home():
    return "AI News Analyzer API is running!"


# report funtion or response or main output ade with ai
def build_markdown_report(sector, news_list, summary, analysis):
    md = f"# Sector Analysis Report: {sector.title()}\n\n"

    md += "## 📰 Top News Headlines\n"
    for i, item in enumerate(news_list, 1):
        md += f"{i}. [{item['title']}]({item['link']})\n"

    md += "\n## 🧠 AI Summary\n"
    md += summary + "\n"

    md += "\n## 📊 AI Analysis\n"
    md += analysis + "\n"

    md += "\n---\n_Report generated automatically by the AI News Analyzer API._\n"

    return md

if __name__ == "__main__":
    app.run(debug=True)