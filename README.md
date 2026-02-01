# Articals Wala - Daily News India 📰

**Your Daily News Companion** - Auto-generated news articles from India's top sources, delivered fresh every day at 7:00 AM IST.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## ✨ Features

- 📰 **Daily Auto-Generated Articles** - Fresh news every morning at 7:00 AM IST
- 🔍 **Smart Search** - Find articles by keywords across titles, summaries, and content
- 📊 **Category Filtering** - Browse by Business, Politics, Technology, Sports, Science, Health, and Environment
- 🔥 **Trending News** - Top 5 trending articles based on engagement scores
- 📅 **News Archive** - Access articles from previous days
- 📱 **Responsive Design** - Beautiful dark theme optimized for all devices
- ⚡ **Lightning Fast** - No external API calls, all data stored locally

## 🚀 Live Demo

**[View Live App on Streamlit Cloud](https://your-app-url.streamlit.app)** *(Update this after deployment)*

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Data Storage:** Local JSON files
- **Timezone:** Asia/Kolkata (IST)
- **Theme:** Custom dark theme with GitHub-inspired design

## 📦 Installation

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/articalswala.git
   cd articalswala
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run frontend/app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

## ☁️ Deploy to Streamlit Community Cloud

### Step-by-Step Deployment Guide

1. **Push to GitHub**
   - Create a new public repository on GitHub
   - Push your code:
     ```bash
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/yourusername/articalswala.git
     git push -u origin main
     ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository: `yourusername/articalswala`
   - Set main file path: `frontend/app.py`
   - Click "Deploy"!

3. **Wait for deployment**
   - Streamlit Cloud will install dependencies and start your app
   - You'll get a free URL: `https://your-app-name.streamlit.app`

## 📁 Project Structure

```
articalswala/
├── frontend/
│   ├── app.py              # Main Streamlit application
│   └── utils.py            # Backend utilities and data management
├── data/
│   └── articles/           # JSON files with daily articles
├── .streamlit/
│   └── config.toml         # Streamlit configuration
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore file
└── README.md              # This file
```

## 🎨 Features in Detail

### Article Generation
- Automatically generates 10 articles daily from mock data
- Articles include titles, summaries, full content, tags, and metadata
- Engagement scores calculated based on keywords and topics

### Search & Filter
- Real-time search across all article fields
- Category-based filtering
- Responsive search results

### Trending Algorithm
- Calculates engagement scores using power words
- Highlights top 5 trending articles
- Visual trending badges on high-engagement articles

### Data Persistence
- Articles stored as JSON files by date
- Archive accessible through date selector
- Automatic cleanup of old articles (optional)

## 🔧 Configuration

### Custom Theme
Edit `.streamlit/config.toml` to customize colors:
```toml
[theme]
primaryColor = "#1a73e8"
backgroundColor = "#0d1117"
secondaryBackgroundColor = "#1c2128"
textColor = "#c9d1d9"
```

### Article Generation
Modify `frontend/utils.py` to customize:
- Mock article data
- Engagement score calculation
- Content generation templates

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

Made with ❤️ in India

## 🙏 Acknowledgments

- News sources: Times of India & The Hindu
- Built with [Streamlit](https://streamlit.io)
- Inspired by modern news aggregators

---

**Note:** This is a demonstration project with auto-generated mock articles. For production use, integrate with real news APIs.
