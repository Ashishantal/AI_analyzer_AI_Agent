# 📰 AI News Analyzer API made Ashish antal 
Analyze real-time sector news, generate summaries, and get AI-powered insights.

This project scrapes Google News RSS based on a sector (e.g., technology, finance, healthcare), summarizes top articles using Gemini API, and returns a structured data report.

---

## 🚀 Features

- 🔍 Sector-based news scraping  
- 🤖 AI-powered summary (Gemini API)  
- 📊 AI-powered sector analysis  
- 🔑 API key validation  
- 🚫 Rate limiting  
- 📄 Clean JSON response  
- 🌐 CORS enabled

---

# 📁 Project Structure
project/
│── app.py
│── ai_work.py
│── api_check.py
│── new_scrap.py
│── request_ki_limit.py
│── .env
│── requirements.txt

## run on  your browser
http://127.0.0.1:5000/analyze/technology?apikey=YOUR_API_KEY

 ⚙️ Setup Instructions

## 1️⃣ Clone the project

git clone <your_repo>
cd project

## 2️⃣ Create a virtual environment

python -m venv env
env\Scripts\activate

## 3️⃣ Install dependencies

pip install -r requirements.txt

## 4️⃣ Add environment variables  
Create a `.env` file:

API_KEY=your_key_here
GEMINI_API_KEY=your_gemini_key_here

## 5️⃣ Run the API

python app.py
Server will start at:
http://127.0.0.1:5000/



## 🔎 **1. Analyze Sector News**

### **Endpoint**

GET /analyze/<sector>



## 🔑 Required Header

X-API-KEY: your_api_key_here## 🎯 **Sample Request**

GET http://127.0.0.1:5000/analyze/technology
X-API-KEY: 123456
## 📤 **Response Format (JSON)**

```json
{
  "sector": "technology",
  "total_news": 10,
  "summary": "AI-generated summary here...",
  "analysis": "AI-generated analysis here...",
  "news": [
    {
      "title": "Example headline",
      "link": "https://news.example.com/article"
    }
  ]
}
