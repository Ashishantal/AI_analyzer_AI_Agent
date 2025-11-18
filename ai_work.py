import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def summarize_news(news_list):
    """Return summary of news."""
    
    if not news_list:
        return "No news available for summary."

    text_data = "\n".join(
        [f"{i+1}. {item['title']} - {item['link']}" for i, item in enumerate(news_list)]
    )

    prompt = f"""
    Summarize the following market news into some bullet points.
    Make it simple and clear.

    NEWS DATA:
    {text_data}
    """

    try:
        response =  model.generate_content(
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Summary error: {str(e)}"
    


def analyze_sector_news(sector, news_list):
    f"""By using ai (google gemini in this case) analyze the news list and return insights"""
    new_text = "\n".join([f"- {news['title']}" for news in news_list])

    prompt = f"""Analyze the following news related to {sector}:
    newss DATA:
    {new_text}
    little detail {sector} sector me based  news:
    Provide summary of the trends and insights in bullet points.

    # key point

    # summary

    """
    try:
        response = model.generate_content(
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Analysis error: {str(e)}"

     