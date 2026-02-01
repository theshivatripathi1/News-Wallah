"""
Articals Wala - Backend Utilities
All backend logic for article generation and data management
"""

from datetime import datetime, timedelta
import json
import os
import re
import pytz
from typing import List, Dict, Optional

# ============================================
# CONFIGURATION
# ============================================

# Data directory setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
ARTICLES_DIR = os.path.join(DATA_DIR, "articles")
STATS_FILE = os.path.join(DATA_DIR, "stats.json")

# Ensure directories exist
os.makedirs(ARTICLES_DIR, exist_ok=True)

# ============================================
# MOCK DATA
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

# ============================================
# DATA MANAGEMENT FUNCTIONS
# ============================================

def generate_daily_articles() -> List[dict]:
    """Generate articles for the current day"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    
    # Check if articles already exist for today
    filepath = os.path.join(ARTICLES_DIR, f"articles_{today}.json")
    if os.path.exists(filepath):
        print(f"[INFO] Articles already exist for {today}")
        return load_articles(today)
    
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
    save_articles(today, articles)
    print(f"[INFO] Generated {len(articles)} articles for {today}")
    return articles

def load_articles(date_str: str) -> List[dict]:
    """Load articles for a specific date"""
    filepath = os.path.join(ARTICLES_DIR, f"articles_{date_str}.json")
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to load articles: {e}")
        return []

def save_articles(date_str: str, articles: List[dict]):
    """Save articles for a specific date"""
    filepath = os.path.join(ARTICLES_DIR, f"articles_{date_str}.json")
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(articles, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[ERROR] Failed to save articles: {e}")

def get_available_dates() -> List[dict]:
    """Get list of dates with available articles"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    yesterday = (datetime.now(ist) - timedelta(days=1)).strftime('%Y-%m-%d')
    
    dates = []
    try:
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
    except Exception as e:
        print(f"[ERROR] Failed to get available dates: {e}")
    
    dates.sort(key=lambda x: x['date'], reverse=True)
    return dates

def get_categories() -> Dict[str, int]:
    """Get article count by category"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        articles = generate_daily_articles()
    
    categories = {}
    for article in articles:
        cat = article['topic']['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    return categories

def get_trending() -> List[dict]:
    """Get trending articles (sorted by engagement score)"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        articles = generate_daily_articles()
    
    # Sort by engagement score and return top 5
    sorted_articles = sorted(articles, key=lambda x: x['topic']['engagement_score'], reverse=True)
    return sorted_articles[:5]

def search_articles(query: str) -> List[dict]:
    """Search articles by query"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        articles = generate_daily_articles()
    
    query_lower = query.lower()
    results = [
        article for article in articles
        if query_lower in article['topic']['title'].lower()
        or query_lower in article['summary'].lower()
        or query_lower in article['content'].lower()
    ]
    
    return results

def get_article_by_id(article_id: str) -> Optional[dict]:
    """Get a specific article by ID"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    for article in articles:
        if article['id'] == article_id:
            return article
    
    return None

def get_today_articles() -> List[dict]:
    """Get articles for today, generating if needed"""
    ist = pytz.timezone('Asia/Kolkata')
    today = datetime.now(ist).strftime('%Y-%m-%d')
    articles = load_articles(today)
    
    if not articles:
        articles = generate_daily_articles()
    
    return articles

# ============================================
# VISITOR TRACKING
# ============================================

def get_visitor_count() -> int:
    """Get total visitor count"""
    try:
        if os.path.exists(STATS_FILE):
            with open(STATS_FILE, 'r', encoding='utf-8') as f:
                stats = json.load(f)
                return stats.get('total_visitors', 0)
    except Exception as e:
        print(f"[ERROR] Failed to read visitor count: {e}")
    return 0

def increment_visitor_count() -> int:
    """Increment and return visitor count"""
    try:
        # Load existing stats
        stats = {'total_visitors': 0, 'daily_visitors': {}}
        if os.path.exists(STATS_FILE):
            with open(STATS_FILE, 'r', encoding='utf-8') as f:
                stats = json.load(f)
        
        # Increment total visitors
        stats['total_visitors'] = stats.get('total_visitors', 0) + 1
        
        # Track daily visitors
        ist = pytz.timezone('Asia/Kolkata')
        today = datetime.now(ist).strftime('%Y-%m-%d')
        if 'daily_visitors' not in stats:
            stats['daily_visitors'] = {}
        stats['daily_visitors'][today] = stats['daily_visitors'].get(today, 0) + 1
        
        # Save stats
        with open(STATS_FILE, 'w', encoding='utf-8') as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
        
        return stats['total_visitors']
    except Exception as e:
        print(f"[ERROR] Failed to increment visitor count: {e}")
        return 0

def get_daily_visitors() -> int:
    """Get today's visitor count"""
    try:
        if os.path.exists(STATS_FILE):
            with open(STATS_FILE, 'r', encoding='utf-8') as f:
                stats = json.load(f)
                ist = pytz.timezone('Asia/Kolkata')
                today = datetime.now(ist).strftime('%Y-%m-%d')
                return stats.get('daily_visitors', {}).get(today, 0)
    except Exception as e:
        print(f"[ERROR] Failed to read daily visitors: {e}")
    return 0
