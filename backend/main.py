from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from services.zepto_scraper import ZeptoScraper
from services.swiggy_scraper import SwiggyScraper

app = FastAPI(
    title="Multi E-commerce Price Comparison API",
    description="Get real-time prices from Zepto, Swiggy Instamart, Blinkit, and other quick commerce platforms",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize scrapers
zepto_scraper = ZeptoScraper()
swiggy_scraper = SwiggyScraper()


# Request/Response models
class SearchRequest(BaseModel):
    product_name: str


class Product(BaseModel):
    name: str
    price: float
    original_price: Optional[float] = None
    image_url: Optional[str] = None
    product_url: Optional[str] = None
    platform: str
    in_stock: bool = True
    discount: Optional[str] = None


class SearchResponse(BaseModel):
    query: str
    products: List[Product]
    total_results: int


@app.get("/")
async def root():
    return {
        "message": "Multi E-commerce Price Comparison API",
        "version": "0.1.0",
        "endpoints": {
            "/search": "Search products across platforms",
            "/health": "Health check",
            "/docs": "API documentation"
        }
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "platforms": ["zepto", "swiggy_instamart"],
        "version": "0.1.0"
    }


@app.post("/search", response_model=SearchResponse)
async def search_products(request: SearchRequest):
    """
    Search for products across multiple platforms.
    Currently supports: Zepto, Swiggy Instamart
    """
    if not request.product_name or len(request.product_name.strip()) < 2:
        raise HTTPException(
            status_code=400, 
            detail="Product name must be at least 2 characters"
        )
    
    try:
        # Search on both platforms in parallel (can be optimized with asyncio.gather)
        zepto_products = await zepto_scraper.search(request.product_name)
        swiggy_products = await swiggy_scraper.search(request.product_name)
        
        # Combine results from all platforms
        all_products = zepto_products + swiggy_products
        
        # If no products found from any platform, return helpful message
        if not all_products:
            print("⚠️ No products found from any platform")
        
        return SearchResponse(
            query=request.product_name,
            products=all_products,
            total_results=len(all_products)
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error searching products: {str(e)}"
        )


@app.get("/search/{product_name}", response_model=SearchResponse)
async def search_products_get(product_name: str):
    """GET endpoint for searching products"""
    request = SearchRequest(product_name=product_name)
    return await search_products(request)


if __name__ == "__main__":
    uvicorn.run(
        "main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True
    )

