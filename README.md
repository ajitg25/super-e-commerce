# 🛒 Multi E-commerce Price Comparison

Compare prices across multiple quick commerce platforms (Zepto, Swiggy Instamart, Blinkit, etc.) in one place.

## 🎯 Project Overview

This project helps you find the best prices for grocery items across different quick commerce delivery apps. Built with modern tech stack:

- **Backend**: FastAPI + Python + Selenium (Web Scraping)
- **Frontend**: Next.js + TypeScript + Tailwind CSS

## ✨ Features

- 🔍 Search products across multiple platforms
- 💰 Compare prices instantly
- 🏆 Highlights the best deal
- 📊 Group results by platform
- 🎨 Beautiful, modern UI
- ⚡ Fast and responsive

## 🚀 Quick Start

### Method 1: Run Both Servers Together (Recommended)

```bash
# From project root
./run.sh
```

This will start:
- Backend on `http://localhost:8000`
- Frontend on `http://localhost:3000`

### Method 2: Run Separately

**Backend:**
```bash
cd backend
poetry install
poetry run python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 📁 Project Structure

```
multiecom/
├── backend/              # FastAPI backend
│   ├── main.py          # API server
│   ├── services/        # Platform scrapers
│   │   ├── zepto_scraper.py
│   │   └── swiggy_scraper.py
│   ├── pyproject.toml   # Poetry dependencies
│   └── README.md
│
├── frontend/            # Next.js frontend
│   ├── app/            # Next.js 14 app directory
│   ├── components/     # React components
│   ├── types/          # TypeScript types
│   ├── package.json
│   └── README.md
│
├── run.sh              # Script to run both servers
└── README.md           # This file
```

## 🌐 Platforms Supported

- ✅ **Zepto** - Selenium scraping (work in progress)
- ✅ **Swiggy Instamart** - Selenium scraping (work in progress)
- 🔜 **Blinkit** - Coming soon
- 🔜 **Flipkart Minutes** - Coming soon
- 🔜 **BigBasket** - Coming soon

## ⚠️ Important Notes

### Web Scraping Status

The scrapers are implemented but may return empty results due to:
- Anti-bot protection on e-commerce sites
- Location verification requirements
- Dynamic content loading
- Authentication requirements

**Current Behavior:**
- Scrapers attempt to fetch real data
- If scraping fails, returns empty results (no products found)
- Frontend shows appropriate error message

### Legal & Ethical

- ⚠️ Web scraping may violate Terms of Service
- 📚 This is for **educational purposes only**
- 🤝 Consider reaching out to platforms for partnerships
- ⚡ Use responsibly with rate limiting

## 🛠️ Development

### Prerequisites

**Backend:**
- Python 3.9+
- Poetry
- Chrome browser (for Selenium)

**Frontend:**
- Node.js 18+
- npm or yarn

### Environment Setup

**Backend:**
```bash
cd backend
poetry install
```

**Frontend:**
```bash
cd frontend
npm install
```

## 📊 API Endpoints

### Search Products
```bash
GET  /search/{product_name}
POST /search
```

**Example:**
```bash
curl http://localhost:8000/search/milk
```

**Response:**
```json
{
  "query": "milk",
  "total_results": 0,
  "products": []
}
```

## 🎨 UI Features

- Smart search bar with suggestions
- Platform-specific color coding
- Best price highlighting
- Discount badges
- Responsive grid layout
- Empty state messages
- Error handling

## 📝 Next Steps

### To Get Real Data:

1. **Analyze HTML Structure**
   - Inspect saved HTML at `/tmp/zepto_page.html` and `/tmp/swiggy_page.html`
   - Find correct CSS selectors for product cards
   - Update parsing logic in scrapers

2. **Handle Location Popups**
   - Use Selenium to click location selection
   - Set cookies for location
   - Handle geolocation prompts

3. **Improve Parsing**
   - Extract JSON from Next.js script tags
   - Handle dynamic content loading
   - Add retry logic

### To Improve UI:

- Add filters (price range, discount %)
- Sort by price, discount, platform
- Add favorites/wishlist
- Show price history
- Dark mode
- Mobile app version

## 🤝 Contributing

This is a personal/educational project. Feel free to fork and experiment!

## 📄 License

MIT License - Free for personal and educational use.

---

**Built with ❤️ for comparing grocery prices**

