"""
Articals Wala - Frontend
Streamlit frontend for news articles
"""

import streamlit as st
from datetime import datetime
import pytz

# Import local utilities
from utils import (
    get_today_articles,
    get_available_dates,
    get_trending,
    get_categories,
    search_articles,
    load_articles,
    increment_visitor_count,
    get_visitor_count,
    get_daily_visitors
)

# ============================================
# PAGE CONFIGURATION - MUST BE FIRST
# ============================================
st.set_page_config(
    page_title="Articals Wala - Daily News India",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# SESSION STATE INITIALIZATION
# ============================================
def init_session_state():
    """Initialize all session state variables"""
    defaults = {
        'articles': [],
        'view': 'list',
        'selected_article': None,
        'search': "",
        'category': "All",
        'selected_date': datetime.now(pytz.timezone('Asia/Kolkata')).strftime('%Y-%m-%d'),
        'dates': [],
        'trending': [],
        'categories': {},
        'loading': False,
        'error': None,
        'visitor_counted': False,
        'total_visitors': 0,
        'daily_visitors': 0
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    
    # Track visitor on first load
    if not st.session_state.visitor_counted:
        st.session_state.total_visitors = increment_visitor_count()
        st.session_state.daily_visitors = get_daily_visitors()
        st.session_state.visitor_counted = True
    else:
        # Update counts without incrementing
        st.session_state.total_visitors = get_visitor_count()
        st.session_state.daily_visitors = get_daily_visitors()

init_session_state()

# ============================================
# DATA LOADING FUNCTIONS
# ============================================
def load_all_data():
    """Load all initial data from local storage"""
    if not st.session_state.articles:
        articles = get_today_articles()
        if articles:
            st.session_state.articles = articles
    
    if not st.session_state.dates:
        dates = get_available_dates()
        if dates:
            st.session_state.dates = dates
    
    if not st.session_state.trending:
        trending = get_trending()
        if trending:
            st.session_state.trending = trending
    
    if not st.session_state.categories:
        categories = get_categories()
        if categories:
            st.session_state.categories = categories

# Load data on startup
load_all_data()

# ============================================
# CUSTOM CSS - FULL WIDTH LAYOUT
# ============================================
custom_css = """
<style>
/* ============================================
   BASE STYLES - DARK THEME
   ============================================ */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: #0d1117 !important;
    background-color: #0d1117 !important;
}

.stApp {
    background: linear-gradient(135deg, #0d1117 0%, #161b22 50%, #21262d 100%) !important;
    background-attachment: fixed !important;
}

/* ============================================
   MAIN CONTAINER - FULL WIDTH
   ============================================ */
.main .block-container {
    padding: 0 !important;
    max-width: 100% !important;
    width: 100% !important;
    margin: 0 !important;
}

/* Fix Streamlit's internal containers */
.st-emotion-cache-1jicfl2,
.st-emotion-cache-1wmy9hl,
.st-emotion-cache-12w3qmm,
.st-emotion-cache-1dp5vir,
.st-emotion-cache-1v0mbdj {
    max-width: 100% !important;
    width: 100% !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
}

/* ============================================
   HIDE STREAMLIT ELEMENTS
   ============================================ */
#MainMenu, footer, header, .stDeployButton { 
    display: none !important; 
}

[data-testid="stSidebar"] { 
    display: none !important; 
}

/* ============================================
   HEADER STYLES
   ============================================ */
.header-container {
    background: linear-gradient(90deg, #1a73e8, #4285f4);
    padding: 15px 30px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
}

.header-left {
    display: flex;
    align-items: center;
    gap: 15px;
}

.header-icon {
    font-size: 32px;
}

.header-title {
    font-size: 24px;
    font-weight: bold;
    color: white;
    margin: 0;
}

.header-subtitle {
    font-size: 12px;
    color: rgba(255,255,255,0.8);
    margin: 0;
}

.header-right {
    text-align: right;
    color: white;
}

.header-date {
    font-size: 14px;
    margin-bottom: 2px;
}

.header-time {
    font-size: 12px;
    opacity: 0.8;
}

/* ============================================
   MAIN LAYOUT - TWO COLUMNS
   ============================================ */
.main-layout {
    display: flex;
    padding: 20px;
    gap: 25px;
    max-width: 100%;
}

.content-area {
    flex: 5;
    min-width: 0;
}

.sidebar-area {
    flex: 2;
    min-width: 280px;
    max-width: 350px;
}

/* ============================================
   SEARCH & FILTER
   ============================================ */
.search-filter-container {
    display: flex;
    gap: 15px;
    margin-bottom: 15px;
    align-items: center;
}

.search-input {
    flex: 1;
}

.search-input input {
    background: #21262d !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    color: #c9d1d9 !important;
    padding: 10px 15px !important;
    font-size: 14px !important;
}

.search-input input:focus {
    border-color: #58a6ff !important;
    box-shadow: 0 0 0 2px rgba(88, 166, 255, 0.2) !important;
}

/* Segmented Control Styling */
.stSegmentedControl > div {
    background: #21262d !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    padding: 3px !important;
}

.stSegmentedControl button {
    background: transparent !important;
    color: #c9d1d9 !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 8px 16px !important;
    font-size: 13px !important;
}

.stSegmentedControl button[aria-selected="true"] {
    background: #1a73e8 !important;
    color: white !important;
}

/* ============================================
   ARTICLE COUNT
   ============================================ */
.article-count {
    color: #8b949e;
    font-size: 13px;
    margin: 15px 0;
}

/* ============================================
   ARTICLE CARDS
   ============================================ */
.article-card {
    border-top: 1px solid #30363d;
    padding: 20px 0;
    margin-bottom: 5px;
}

.article-badges {
    display: flex;
    gap: 8px;
    margin-bottom: 12px;
    flex-wrap: wrap;
}

.badge {
    padding: 4px 12px;
    border-radius: 15px;
    font-size: 12px;
    font-weight: 500;
}

.badge-source {
    background: #1a73e8;
    color: white;
}

.badge-category {
    background: #21262d;
    color: #58a6ff;
    border: 1px solid #30363d;
}

.badge-trending {
    background: linear-gradient(90deg, #ff4444, #ff6b6b);
    color: white;
}

.article-title {
    color: #fff;
    font-size: 18px;
    margin: 12px 0;
    line-height: 1.4;
    font-weight: 600;
}

.article-summary {
    color: #8b949e;
    font-size: 14px;
    line-height: 1.6;
    margin: 10px 0;
}

.article-meta {
    display: flex;
    align-items: center;
    gap: 20px;
    margin: 15px 0;
    flex-wrap: wrap;
}

.meta-info {
    color: #6e7681;
    font-size: 12px;
}

.article-tags {
    display: flex;
    gap: 6px;
}

.tag {
    background: #21262d;
    color: #8b949e;
    padding: 3px 10px;
    border-radius: 10px;
    font-size: 11px;
}

.read-btn-container {
    display: flex;
    justify-content: flex-end;
    margin-top: 10px;
}

/* ============================================
   BUTTONS
   ============================================ */
.stButton > button {
    background: #21262d !important;
    color: #c9d1d9 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-size: 14px !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    background: #30363d !important;
    border-color: #58a6ff !important;
}

/* Trending buttons */
.trending-btn button {
    width: 100% !important;
    text-align: left !important;
    margin-bottom: 8px !important;
    font-size: 13px !important;
    padding: 12px 15px !important;
    line-height: 1.4 !important;
}

/* ============================================
   SIDEBAR WIDGETS
   ============================================ */
.sidebar-widget {
    background: #1c2128;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
    border: 1px solid #30363d;
    text-align: center;
}

.widget-icon {
    font-size: 32px;
    margin-bottom: 10px;
}

.widget-title {
    font-size: 15px;
    font-weight: bold;
    color: #fff;
    margin-bottom: 5px;
}

.widget-subtitle {
    font-size: 12px;
    color: #8b949e;
}

.sidebar-section-title {
    color: #fff;
    font-size: 15px;
    font-weight: bold;
    margin: 20px 0 12px 0;
}

.sidebar-section-title.trending {
    color: #ff9800;
}

.sidebar-section-title.categories {
    color: #58a6ff;
}

/* Selectbox */
.stSelectbox > div > div > div {
    background: #21262d !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    color: #c9d1d9 !important;
}

/* Category items */
.category-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #c9d1d9;
    font-size: 14px;
    padding: 8px 0;
    border-bottom: 1px solid #21262d;
}

.category-count {
    background: #21262d;
    color: #58a6ff;
    padding: 3px 12px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: bold;
}

/* ============================================
   ARTICLE DETAIL VIEW
   ============================================ */
.back-btn button {
    background: transparent !important;
    border: none !important;
    color: #58a6ff !important;
    padding: 0 !important;
    font-size: 14px !important;
    margin-bottom: 15px !important;
}

.back-btn button:hover {
    color: #fff !important;
    background: transparent !important;
}

.detail-title {
    color: #fff;
    font-size: 26px;
    margin: 15px 0;
    line-height: 1.3;
    font-weight: 700;
}

.detail-content {
    color: #c9d1d9;
    font-size: 15px;
    line-height: 1.8;
}

.detail-content h2 {
    color: #fff;
    font-size: 20px;
    margin: 25px 0 15px 0;
}

.detail-content ul {
    margin: 15px 0;
    padding-left: 25px;
}

.detail-content li {
    margin: 8px 0;
}

/* ============================================
   FOOTER
   ============================================ */
.footer {
    text-align: center;
    color: #6e7681;
    font-size: 13px;
    line-height: 1.8;
    padding: 30px 20px;
    border-top: 1px solid #30363d;
    margin-top: 30px;
}

.footer strong {
    color: #8b949e;
}

/* ============================================
   ERROR & LOADING STATES
   ============================================ */
.error-message {
    background: #ff444420;
    border: 1px solid #ff4444;
    border-radius: 8px;
    padding: 15px;
    color: #ff6b6b;
    margin: 20px;
}

.info-message {
    background: #1c2128;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 20px;
    text-align: center;
    color: #8b949e;
}

/* ============================================
   SCROLLBAR
   ============================================ */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #0d1117;
}

::-webkit-scrollbar-thumb {
    background: #30363d;
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: #484f58;
}

/* ============================================
   RESPONSIVE DESIGN
   ============================================ */
@media (max-width: 1024px) {
    .main-layout {
        flex-direction: column;
    }
    
    .sidebar-area {
        max-width: 100%;
    }
}

@media (max-width: 768px) {
    .header-container {
        flex-direction: column;
        gap: 10px;
        text-align: center;
    }
    
    .header-right {
        text-align: center;
    }
    
    .search-filter-container {
        flex-direction: column;
    }
    
    .main-layout {
        padding: 10px;
    }
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ============================================
# HEADER COMPONENT
# ============================================
def render_header():
    """Render the header with date and time"""
    ist = pytz.timezone('Asia/Kolkata')
    now = datetime.now(ist)
    
    header_html = f"""
    <div class="header-container">
        <div class="header-left">
            <span class="header-icon">📰</span>
            <div>
                <div class="header-title">Articals Wala</div>
                <div class="header-subtitle">Your Daily News Companion</div>
            </div>
        </div>
        <div class="header-right">
            <div class="header-date">📅 {now.strftime('%A, %B %d, %Y')}</div>
            <div class="header-time">🕐 {now.strftime('%I:%M %p IST')}</div>
        </div>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)

# ============================================
# SIDEBAR COMPONENT
# ============================================
def render_sidebar():
    """Render the sidebar with widgets"""
    
    # Visitor Counter Widget
    st.markdown(f"""
    <div class="sidebar-widget" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border: none;">
        <div class="widget-icon">👥</div>
        <div class="widget-title" style="color: white;">Total Visitors</div>
        <div style="font-size: 32px; font-weight: bold; color: white; margin: 10px 0;">{st.session_state.total_visitors:,}</div>
        <div class="widget-subtitle" style="color: rgba(255,255,255,0.9);">Today: {st.session_state.daily_visitors} visitors</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Auto-Generated Widget
    st.markdown("""
    <div class="sidebar-widget">
        <div class="widget-icon">🤖</div>
        <div class="widget-title">Auto-Generated Daily</div>
        <div class="widget-subtitle">Fresh news at 7:00 AM IST</div>
    </div>
    """, unsafe_allow_html=True)
    
    # News Archive Section
    st.markdown('<div class="sidebar-section-title">📅 News Archive</div>', unsafe_allow_html=True)
    
    if st.session_state.dates:
        date_options = [f"{d['display_date']} ({d['article_count']})" for d in st.session_state.dates]
        selected = st.selectbox("Select date", date_options, label_visibility="collapsed", key="date_select")
        if selected:
            for d in st.session_state.dates:
                display = f"{d['display_date']} ({d['article_count']})"
                if display == selected and st.session_state.selected_date != d['date']:
                    st.session_state.selected_date = d['date']
                    articles = load_articles(d['date'])
                    if articles:
                        st.session_state.articles = articles
                    st.session_state.view = 'list'
                    st.rerun()
    else:
        st.selectbox("Select date", ["Today (10)", "Yesterday (10)"], label_visibility="collapsed", key="date_select_default")
    
    # Trending Now Section
    st.markdown('<div class="sidebar-section-title trending">🔥 Trending Now</div>', unsafe_allow_html=True)
    
    trending_items = st.session_state.trending if st.session_state.trending else []
    
    if trending_items:
        for i, t in enumerate(trending_items[:5]):
            title = t['topic']['title'][:65] + "..." if len(t['topic']['title']) > 65 else t['topic']['title']
            if st.button(title, key=f"trend_{i}"):
                st.session_state.selected_article = t
                st.session_state.view = 'detail'
                st.rerun()
    else:
        # Fallback trending items
        fallback_trending = [
            "In Focus podcast | What would India's markets expect from Union Budget 2026?",
            "PM Modi announces new economic reforms to boost India's growth",
            "India vs Australia: Virat Kohli's century puts India in strong position",
            "New AI policy unveiled: India aims to become global AI hub",
            "Stock market hits all-time high as Sensex crosses 75,000"
        ]
        for i, title in enumerate(fallback_trending):
            display_title = title[:65] + "..." if len(title) > 65 else title
            st.button(display_title, key=f"trend_fallback_{i}", disabled=True)
    
    # Categories Section
    st.markdown('<div class="sidebar-section-title categories">📊 Categories</div>', unsafe_allow_html=True)
    
    categories = st.session_state.categories if st.session_state.categories else {
        "Business": 4, "Politics": 3, "Technology": 2, "Sports": 1, "Science": 1
    }
    
    for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        st.markdown(f"""
        <div class="category-item">
            <span>{cat}</span>
            <span class="category-count">{count}</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# ARTICLE LIST VIEW
# ============================================
def render_article_list():
    """Render the list of articles"""
    
    # Search and Filter Row
    search_col, filter_col = st.columns([2, 3])
    
    with search_col:
        search = st.text_input("Search", st.session_state.search, 
                               placeholder="🔍 Search articles...", 
                               label_visibility="collapsed",
                               key="search_input")
        if search != st.session_state.search:
            st.session_state.search = search
            if search:
                results = search_articles(search)
                if results is not None:
                    st.session_state.articles = results
            else:
                articles = get_today_articles()
                if articles:
                    st.session_state.articles = articles
    
    with filter_col:
        cats = ["All"] + list(st.session_state.categories.keys()) if st.session_state.categories else ["All", "Business", "Politics", "Technology", "Sports", "Science"]
        cat = st.selectbox("Filter by Category", cats, 
                          index=cats.index(st.session_state.category) if st.session_state.category in cats else 0,
                          label_visibility="collapsed",
                          key="category_filter")
        if cat != st.session_state.category:
            st.session_state.category = cat
            st.rerun()
    
    # Filter articles
    filtered = st.session_state.articles if st.session_state.articles else []
    
    if st.session_state.category != "All":
        filtered = [a for a in filtered if a.get('topic', {}).get('category') == st.session_state.category]
    
    # Article Count
    st.markdown(f'<div class="article-count">📰 {len(filtered)} articles</div>', unsafe_allow_html=True)
    
    # Render Articles
    if filtered:
        for article in filtered:
            render_article_card(article)
    else:
        st.markdown("""
        <div class="info-message">
            📰 No articles found. News will appear at 7:00 AM IST daily.<br>
            <small>Make sure the backend API is running on localhost:8000</small>
        </div>
        """, unsafe_allow_html=True)

def render_article_card(article):
    """Render a single article card"""
    topic = article.get('topic', {})
    is_trending = topic.get('engagement_score', 0) > 80
    
    # Badges
    badges_html = '<div class="article-badges">'
    badges_html += f'<span class="badge badge-source">{topic.get("source", "Unknown")}</span>'
    badges_html += f'<span class="badge badge-category">{topic.get("category", "General")}</span>'
    if is_trending:
        badges_html += '<span class="badge badge-trending">🔥 TRENDING</span>'
    badges_html += '</div>'
    st.markdown(badges_html, unsafe_allow_html=True)
    
    # Title
    st.markdown(f'<div class="article-title">{topic.get("title", "Untitled")}</div>', unsafe_allow_html=True)
    
    # Summary
    st.markdown(f'<div class="article-summary">{article.get("summary", "")}</div>', unsafe_allow_html=True)
    
    # Meta
    tags_html = ''.join([f'<span class="tag">{tag}</span>' for tag in article.get('tags', [])[:3]])
    st.markdown(f"""
    <div class="article-meta">
        <span class="meta-info">⏱️ {article.get('read_time', '2 min')} • {article.get('word_count', 0)} words</span>
        <div class="article-tags">{tags_html}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Read Button
    btn_cols = st.columns([6, 1])
    with btn_cols[1]:
        if st.button("📖 Read", key=f"read_{article.get('id')}"):
            st.session_state.selected_article = article
            st.session_state.view = 'detail'
            st.rerun()
    
    st.markdown('<div class="article-card"></div>', unsafe_allow_html=True)

# ============================================
# ARTICLE DETAIL VIEW
# ============================================
def render_article_detail():
    """Render the article detail view"""
    article = st.session_state.selected_article
    topic = article.get('topic', {})
    
    # Back Button
    if st.button("← Back to News", key="back_btn"):
        st.session_state.view = 'list'
        st.session_state.selected_article = None
        st.rerun()
    
    st.markdown("<hr style='border: none; border-top: 1px solid #30363d; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Badges
    badges_html = f"""
    <div class="article-badges">
        <span class="badge badge-source">{topic.get('source', 'Unknown')}</span>
        <span class="badge badge-category">{topic.get('category', 'General')}</span>
    </div>
    """
    st.markdown(badges_html, unsafe_allow_html=True)
    
    # Title
    st.markdown(f'<div class="detail-title">{topic.get("title", "Untitled")}</div>', unsafe_allow_html=True)
    
    # Meta
    st.markdown(f"""
    <div class="article-meta">
        <span class="meta-info">📅 {article.get('published_date', st.session_state.selected_date)} • 
        ⏱️ {article.get('read_time', '2 min')} • 📝 {article.get('word_count', 0)} words</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr style='border: none; border-top: 1px solid #30363d; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Content
    content = article.get('content', 'Content not available.')
    content = content.replace('# ', '## ')
    st.markdown(f'<div class="detail-content">{content}</div>', unsafe_allow_html=True)
    
    # Tags
    if article.get('tags'):
        tags_html = ''.join([f'<span class="tag">{tag}</span>' for tag in article.get('tags')])
        st.markdown(f"<p style='margin-top: 25px;'><strong style='color: #fff;'>Tags:</strong> {tags_html}</p>", unsafe_allow_html=True)

# ============================================
# FOOTER COMPONENT
# ============================================
def render_footer():
    """Render the footer"""
    st.markdown("""
    <div class="footer">
        <strong>Articals Wala</strong> • Your Daily News Companion<br>
        Sources: Times of India & The Hindu • Auto-updates at 7:00 AM IST<br>
        Made with ❤️ in India
    </div>
    """, unsafe_allow_html=True)

# ============================================
# MAIN APPLICATION
# ============================================
def main():
    """Main application entry point"""
    
    # Render Header
    render_header()
    
    # Show error if any
    if st.session_state.error:
        st.markdown(f'<div class="error-message">{st.session_state.error}</div>', unsafe_allow_html=True)
    
    # Main Layout
    main_col, sidebar_col = st.columns([5, 2])
    
    with sidebar_col:
        render_sidebar()
    
    with main_col:
        if st.session_state.view == 'list':
            render_article_list()
        elif st.session_state.view == 'detail':
            render_article_detail()
    
    # Render Footer
    render_footer()

# Run the app
if __name__ == "__main__":
    main()
