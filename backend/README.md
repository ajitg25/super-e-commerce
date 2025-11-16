# Multi E-commerce Price Comparison API

A FastAPI backend that fetches real-time product prices from quick commerce platforms like Zepto, Blinkit, etc.

## 🎯 Features

- ✅ RESTful API with FastAPI
- ✅ Search products across multiple platforms
- ✅ Web scraping with Selenium
- ✅ Async/await support
- ✅ Auto-generated API docs (Swagger/ReDoc)
- ✅ CORS enabled for frontend integration

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Poetry (for dependency management)
- Chrome browser (for Selenium)

### Installation

1. **Install Poetry** (if not already installed):
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

2. **Install dependencies**:
```bash
cd backend
poetry install
```

3. **Run the server**:
```bash
poetry run python main.py
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔍 API Endpoints

### Search Products

**POST** `/search`
```json
{
  "product_name": "paneer"
}
```

**GET** `/search/{product_name}`
```
GET /search/paneer
```

**Response**:
```json
{
  "query": "paneer",
  "total_results": 3,
  "products": [
    {
      "name": "Paneer - Fresh Pack (1kg)",
      "price": 89.0,
      "original_price": 120.0,
      "discount": "26% OFF",
      "platform": "Zepto",
      "in_stock": true,
      "image_url": "https://...",
      "product_url": "https://..."
    }
  ]
}
```

## 📦 Project Structure

```
backend/
├── main.py                 # FastAPI application
├── services/
│   ├── __init__.py
│   └── zepto_scraper.py   # Zepto scraping logic
├── pyproject.toml         # Poetry dependencies
├── README.md
└── .gitignore
```

## 🛠️ Development

### Run with auto-reload:
```bash
poetry run python main.py
```

### Format code:
```bash
poetry run black .
```

### Run linter:
```bash
poetry run ruff check .
```

## 🌐 Supported Platforms

- ✅ Zepto (Selenium-based scraping with mock fallback)
- ✅ Swiggy Instamart (Selenium-based scraping with mock fallback)
- 🔜 Blinkit (coming soon)
- 🔜 Flipkart Minutes (coming soon)
- 🔜 BigBasket (coming soon)

## ⚠️ Important Notes

### Current Status
- API is fully functional
- Currently returns mock data for testing
- Real scraping implementation is ready but not active
- Selenium scraper is implemented but needs HTML selector discovery

### Why Mock Data?
- Web scraping may violate ToS
- Anti-bot measures make scraping difficult
- Location-based content restrictions
- For production, consider official APIs or partnerships

## 📝 Next Steps

1. **Test the API** - Use Swagger UI to test endpoints
2. **Build Frontend** - Create React/Next.js UI
3. **Add More Platforms** - Implement other scrapers
4. **Implement Real Scraping** - Discover HTML selectors
5. **Add Caching** - Cache results to reduce scraping

## 🤝 Contributing

This is a personal/educational project. Feel free to fork and modify!

## 📄 License

MIT License - feel free to use for learning and personal projects.

