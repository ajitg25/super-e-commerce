# Multi E-commerce Price Comparison - Frontend

A beautiful Next.js frontend for comparing prices across quick commerce platforms.

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ or npm/yarn
- Backend API running on `http://localhost:8000`

### Installation

1. **Install dependencies**:
```bash
cd frontend
npm install
# or
yarn install
```

2. **Run the development server**:
```bash
npm run dev
# or
yarn dev
```

3. **Open in browser**:
```
http://localhost:3000
```

## ✨ Features

- 🔍 **Smart Search** - Search products across multiple platforms
- 💰 **Price Comparison** - See prices from Zepto, Swiggy Instamart, and more
- 🏆 **Best Price Highlight** - Automatically highlights the cheapest option
- 📊 **Platform Grouping** - View products grouped by platform
- 🎨 **Beautiful UI** - Modern, responsive design with Tailwind CSS
- ⚡ **Fast** - Built with Next.js 14 and React 18

## 📦 Tech Stack

- **Framework**: Next.js 14
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **API Client**: Axios
- **UI**: React 18

## 🎨 UI Components

- `SearchBar` - Smart search input with suggestions
- `ProductCard` - Beautiful product display cards
- `ProductGrid` - Responsive grid layout

## 🔧 Configuration

### Backend API URL

The frontend connects to `http://localhost:8000` by default. To change this, update the fetch URL in `app/page.tsx`:

```typescript
const response = await fetch(`http://localhost:8000/search/${searchQuery}`)
```

For production, you'll want to use environment variables:

```bash
# .env.local
NEXT_PUBLIC_API_URL=https://your-api-url.com
```

## 📱 Responsive Design

The UI is fully responsive and works on:
- 📱 Mobile (1 column)
- 💻 Tablet (2 columns)
- 🖥️ Desktop (3-4 columns)

## 🎯 Usage

1. **Search** - Type a product name and click Search
2. **Compare** - See prices from multiple platforms
3. **Find Best Deal** - The cheapest option is highlighted
4. **Visit Store** - Click "View on [Platform]" to buy

## 📝 Development

### Build for production:
```bash
npm run build
npm start
```

### Lint code:
```bash
npm run lint
```

## 🚧 Coming Soon

- ⭐ Favorites/Wishlist
- 📈 Price history tracking
- 🔔 Price drop alerts
- 🌓 Dark mode
- 📥 Export comparison

## 📄 License

MIT License - Free for personal and educational use

