"""
Articals Wala - Backend API
FastAPI backend for news articles
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime, timedelta
import json
import os
import re
import pytz
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

# Initialize FastAPI app
app = FastAPI(
    title="Articals Wala API",
    description="Daily News API for India",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
ARTICLES_DIR = os.path.join(DATA_DIR, "articles")
os.makedirs(ARTICLES_DIR, exist_ok=True)

# Scheduler for daily article generation
scheduler = BackgroundScheduler()

# ============================================
# DATA MODELS
# ============================================

class Topic(BaseModel):
    id: str
    title: str
    source: str
    category: str
    engagement_score: int
    seo_slug: str
    meta_description: str

class Article(BaseModel):
    id: str
    topic: Topic
    summary: str
    content: str
    read_time: str
    word_count: int
    tags: List[str]
    published_date: str

class DateInfo(BaseModel):
    date: str
    display_date: str
    article_count: int

# ============================================
# MOCK DATA GENERATOR
# ============================================

MOCK_ARTICLES = [
    {
        "title": "In Focus podcast | What would India's markets and small businesses expect from Union Budget 2026?",
        "source": "The Hindu",
        "category": "Business",
        "summary": "The business community is buzzing with excitement as experts discuss what India's markets and small businesses expect from Union Budget 2026, promising to reshape market dynamics and create new opportunities for growth.",
        "tags": ["Budget", "Economy", "Markets"]
    },
    {
        "title": "MEA rubbishes reference to PM Modi's 2017 Israel visit in Epstein email",
        "source": "The Hindu",
        "category": "Politics",
        "summary": "The Ministry of External Affairs has strongly refuted claims linking Prime Minister Modi's 2017 visit to Israel with any controversial emails, calling them baseless and misleading.",
        "tags": ["Politics", "Foreign Affairs", "India"]
    },
    {
        "title": "India vs Australia: Virat Kohli's century puts India in strong position",
        "source": "Times of India",
        "category": "Sports",
        "summary": "Virat Kohli's magnificent century has put India in a commanding position against Australia in the ongoing Test match. The Indian skipper played a masterful innings under pressure.",
        "tags": ["Cricket", "Virat Kohli", "Test Match"]
    },
    {
        "title": "New AI policy unveiled: India aims to become global AI hub by 2030",
        "source": "The Hindu",
        "category": "Technology",
        "summary": "The government has introduced a new artificial intelligence policy that aims to position India as a global leader in AI technology by 2030, with significant investments in research and development.",
        "tags": ["AI", "Technology", "Policy"]
    },
    {
        "title": "Stock market hits all-time high as Sensex crosses 75,000 mark",
        "source": "Times of India",
        "category": "Business",
        "summary": "Indian stock markets created history as the BSE Sensex crossed the 75,000 mark for the first time, driven by strong foreign inflows and positive corporate earnings.",
        "tags": ["Stock Market", "Sensex", "Investment"]
    },
    {
        "title": "ISRO successfully launches Chandrayaan-4 mission to moon",
        "source": "Times of India",
        "category": "Science",
        "summary": "ISRO has successfully launched the Chandrayaan-4 mission, marking another milestone in India's space exploration journey. The mission aims to explore the lunar south pole region.",
        "tags": ["ISRO", "Space", "Moon Mission"]
    },
    {
        "title": "RBI keeps repo rate unchanged at 6.5% citing inflation concerns",
        "source": "The Hindu",
        "category": "Business",
        "summary": "The Reserve Bank of India has decided to keep the repo rate unchanged at 6.5% for the consecutive meeting, citing persistent inflation concerns and global economic uncertainties.",
        "tags": ["RBI", "Monetary Policy", "Economy"]
    },
    {
        "title": "PM Modi announces new economic reforms to boost India's growth to 8%",
        "source": "Times of India",
        "category": "Politics",
        "summary": "Prime Minister Narendra Modi unveiled a comprehensive set of economic reforms aimed at accelerating India's GDP growth to 8% annually, focusing on manufacturing and infrastructure.",
        "tags": ["PM Modi", "Reforms", "GDP"]
    },
    {
        "title": "Healthcare: India achieves 90% vaccination coverage nationwide",
        "source": "The Hindu",
        "category": "Health",
        "summary": "India has achieved a major milestone in healthcare with 90% vaccination coverage nationwide, marking significant progress in the country's immunization program.",
        "tags": ["Healthcare", "Vaccination", "Public Health"]
    },
    {
        "title": "Renewable energy: Solar capacity crosses 100 GW milestone",
        "source": "Times of India",
        "category": "Environment",
        "summary": "India's solar power capacity has crossed the 100 GW milestone, cementing its position as one of the world's leading renewable energy adopters.",
        "tags": ["Solar Energy", "Renewable", "Environment"]
    }
]

# ============================================
# HELPER FUNCTIONS
# ============================================

def create_slug(title: str) -> str:
    """Create URL-friendly slug from title"""
    slug = re.sub(r'[^\w\s-]', '', title.lower())
    slug = re.sub(r'[-\s]+', '-', slug)
    return slug[:80]

def calculate_engagement_score(title: str, category: str) -> int:
    """Calculate engagement score based on title keywords"""
    score = 50
    power_words = {
        'breaking': 15, 'exclusive': 12, 'urgent': 10, 'shocking': 12,
        'india': 10, 'modi': 12, 'budget': 10, 'ai': 10, 'stock': 8,
        'cricket': 10, 'kohli': 10, 'launch': 8, 'mission': 8
    }
    for word, points in power_words.items():
        if word in title.lower():
            score += points
    return min(score, 100)

def generate_content(title: str, category: str, source: str) -> str:
    """Generate article content"""
    ist = pytz.timezone('Asia/Kolkata')
    date = datetime.now(ist).strftime("%B %d, %Y")
    return f"""# {title}

**Published:** {date} | **Source:** {source} | **Category:** {category}

This is a significant development that has captured national attention. The {category.lower()} sector is witnessing major changes that could have far-reaching implications for India's growth trajectory.

## What Happened

The announcement comes at a crucial juncture when the government is focusing on key policy reforms. Experts suggest this could have significant implications for the upcoming period, with various stakeholders closely monitoring the situation.

## Key Highlights

- Major policy shift expected to impact millions of citizens
- Industry leaders have welcomed the development
- International observers are watching closely
- Expected to boost economic indicators in the coming quarters

## Expert Opinions

Industry leaders have welcomed this development, noting potential for substantial progress. "This is a step in the right direction," said a leading expert in the field.

## Looking Ahead

As the situation evolves, all eyes will be on how this shapes the future landscape. The coming weeks will be crucial in determining the full impact of these developments on the sector and the broader economy.

---

*Article generated by Articals Wala - Your Daily News Companion*"""

def generate_daily_articles():
    """Generate articles for the current day"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    
    # Check if articles already exist for today
    filepath = os.path.join(ARTICLES_DIR, f"articles_{today}.json")
    if os.path.exists(filepath):
        print(f"[INFO] Articles already exist for {today}")
        return
    
    articles = []
    for i, mock in enumerate(MOCK_ARTICLES):
        article_id = f"art_{i}_{today}"
        topic_id = f"topic_{i}_{today}"
        
        content = generate_content(mock["title"], mock["category"], mock["source"])
        word_count = len(content.split())
        read_time = f"{max(1, word_count // 200)} min"
        
        article = {
            "id": article_id,
            "topic": {
                "id": topic_id,
                "title": mock["title"],
                "source": mock["source"],
                "category": mock["category"],
                "engagement_score": calculate_engagement_score(mock["title"], mock["category"]),
                "seo_slug": create_slug(mock["title"]),
                "meta_description": f"Read about {mock['title']} - Latest {mock['category']} news from India"
            },
            "summary": mock["summary"],
            "content": content,
            "read_time": read_time,
            "word_count": word_count,
            "tags": mock["tags"],
            "published_date": today
        }
        articles.append(article)
    
    # Save to file
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    
    print(f"[INFO] Generated {len(articles)} articles for {today}")

def load_articles(date_str: str) -> List[dict]:
    """Load articles for a specific date"""
    filepath = os.path.join(ARTICLES_DIR, f"articles_{date_str}.json")
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

def get_available_dates() -> List[dict]:
    """Get list of dates with available articles"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    yesterday = (datetime.now(ist) - timedelta(days=1)).strftime('%Y-%m-%d')
    
    dates = []
    for filename in os.listdir(ARTICLES_DIR):
        if filename.startswith('articles_') and filename.endswith('.json'):
            date_str = filename.replace('articles_', '').replace('.json', '')
            articles = load_articles(date_str)
            
            if date_str == today:
                display = "Today"
            elif date_str == yesterday:
                display = "Yesterday"
            else:
                display = datetime.strptime(date_str, '%Y-%m-%d').strftime('%b %d, %Y')
            
            dates.append({
                "date": date_str,
                "display_date": display,
                "article_count": len(articles)
            })
    
    dates.sort(key=lambda x: x['date'], reverse=True)
    return dates

# ============================================
# SCHEDULER SETUP
# ============================================

def setup_scheduler():
    """Setup daily article generation at 7:00 AM IST"""
    ist = pytz.timezone('Asia/Kolkata')
    scheduler.add_job(
        generate_daily_articles,
        CronTrigger(hour=7, minute=0, timezone=ist),
        id='daily_article_generation',
        replace_existing=True
    )
    scheduler.start()
    print("[INFO] Scheduler started - Articles will be generated daily at 7:00 AM IST")

# ============================================
# API ENDPOINTS
# ============================================

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Articals Wala API",
        "version": "2.0.0",
        "status": "running"
    }

@app.get("/api/articles", response_model=List[Article])
def get_articles():
    """Get articles for today"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    # If no articles for today, generate them
    if not articles:
        generate_daily_articles()
        articles = load_articles(today)
    
    return articles

@app.get("/api/articles/{date}", response_model=List[Article])
def get_articles_by_date(date: str):
    """Get articles for a specific date (YYYY-MM-DD)"""
    articles = load_articles(date)
    if not articles:
        raise HTTPException(status_code=404, detail="No articles found for this date")
    return articles

@app.get("/api/dates", response_model=List[DateInfo])
def get_dates():
    """Get list of available dates"""
    return get_available_dates()

@app.get("/api/trending", response_model=List[Article])
def get_trending():
    """Get trending articles (sorted by engagement score)"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        generate_daily_articles()
        articles = load_articles(today)
    
    # Sort by engagement score and return top 5
    sorted_articles = sorted(articles, key=lambda x: x['topic']['engagement_score'], reverse=True)
    return sorted_articles[:5]

@app.get("/api/categories")
def get_categories():
    """Get article count by category"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        generate_daily_articles()
        articles = load_articles(today)
    
    categories = {}
    for article in articles:
        cat = article['topic']['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    return categories

@app.get("/api/search")
def search_articles(q: str = ""):
    """Search articles by query"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        generate_daily_articles()
        articles = load_articles(today)
    
    query = q.lower()
    results = [
        article for article in articles
        if query in article['topic']['title'].lower()
        or query in article['summary'].lower()
        or query in article['content'].lower()
    ]
    
    return results

@app.get("/api/article/{article_id}", response_model=Article)
def get_article_by_id(article_id: str):
    """Get a specific article by ID"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    for article in articles:
        if article['id'] == article_id:
            return article
    
    raise HTTPException(status_code=404, detail="Article not found")

@app.get("/article/{date}/{slug}", response_class=HTMLResponse)
def article_page(date: str, slug: str):
    """Get article as HTML page for SEO"""
    articles = load_articles(date)
    
    for article in articles:
        if article['topic']['seo_slug'] == slug:
            html = f"""<!DOCTYPE html>
<html>
<head>
    <title>{article['topic']['title']} | Articals Wala</title>
    <meta name="description" content="{article['topic']['meta_description']}">
    <meta name="keywords" content="{', '.join(article['tags'])}, India News, Daily News">
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #0d1117;
            color: #c9d1d9;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.6;
        }}
        h1 {{ color: #fff; font-size: 28px; margin-bottom: 15px; }}
        .meta {{ color: #6e7681; font-size: 14px; margin-bottom: 20px; }}
        .badge {{ 
            background: #1a73e8; 
            color: #fff; 
            padding: 4px 12px; 
            border-radius: 15px; 
            font-size: 12px; 
            margin-right: 8px;
            display: inline-block;
        }}
        .badge-category {{
            background: #21262d;
            color: #58a6ff;
            border: 1px solid #30363d;
        }}
        .tag {{
            background: #21262d;
            color: #8b949e;
            padding: 4px 12px;
            border-radius: 15px;
            font-size: 12px;
            margin-right: 8px;
            display: inline-block;
        }}
        hr {{ border: none; border-top: 1px solid #30363d; margin: 20px 0; }}
        a {{ color: #58a6ff; text-decoration: none; }}
        .back-link {{ margin-bottom: 20px; display: inline-block; }}
    </style>
</head>
<body>
    <a href="/" class="back-link">← Back to Articals Wala</a>
    <div class="meta">
        <span class="badge">{article['topic']['source']}</span>
        <span class="badge badge-category">{article['topic']['category']}</span>
    </div>
    <h1>{article['topic']['title']}</h1>
    <div class="meta">
        📅 {date} • ⏱️ {article['read_time']} • 📝 {article['word_count']} words
    </div>
    <hr>
    <div>{article['content'].replace(chr(10), '<br>')}</div>
    <hr>
    <div><strong>Tags:</strong> {' '.join([f'<span class="tag">{t}</span>' for t in article['tags']])}</div>
</body>
</html>"""
            return HTMLResponse(html)
    
    return HTMLResponse("<h1>Article not found</h1>", status_code=404)

# ============================================
# STARTUP AND SHUTDOWN
# ============================================

@app.on_event("startup")
def startup():
    """Initialize on startup"""
    print("[INFO] Starting Articals Wala API...")
    
    # Generate articles for today if not exists
    generate_daily_articles()
    
    # Setup scheduler for daily generation
    setup_scheduler()
    
    print("[INFO] Articals Wala API started successfully!")

@app.on_event("shutdown")
def shutdown():
    """Cleanup on shutdown"""
    scheduler.shutdown()
    print("[INFO] Scheduler stopped")

# Run with: uvicorn main:app --host 0.0.0.0 --port 8000 --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
