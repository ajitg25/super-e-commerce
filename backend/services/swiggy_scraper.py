"""
Swiggy Instamart scraper using Selenium for web scraping
"""
from typing import List, Dict, Any
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import re
import json


class SwiggyScraper:
    """Scraper for Swiggy Instamart"""
    
    def __init__(self):
        self.base_url = "https://www.swiggy.com"
        self.instamart_url = f"{self.base_url}/instamart"
        # Swiggy requires location - using a default one for now
        # You may need to update this based on your location
    
    async def search(self, product_name: str) -> List[Dict[str, Any]]:
        """
        Search for products on Swiggy Instamart
        
        Args:
            product_name: Product to search for
            
        Returns:
            List of products with details
        """
        print(f"Searching Swiggy Instamart for: {product_name}")
        
        # Try Selenium scraping first
        products = self._scrape_with_selenium(product_name)
        
        # If scraping fails or returns empty, use mock data
        if not products:
            print("Scraping failed, using mock data")
            products = self._get_mock_data(product_name)
        
        return products
    
    def _scrape_with_selenium(self, product_name: str) -> List[Dict[str, Any]]:
        """
        Scrape Swiggy Instamart using Selenium with real Chrome browser
        """
        products = []
        driver = None
        
        try:
            # Setup Chrome options
            chrome_options = Options()
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument(
                "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
            
            # Initialize driver
            print("Initializing Chrome driver...")
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            driver.set_page_load_timeout(30)
            
            # Navigate to Instamart search page
            # Swiggy Instamart search URL format
            search_url = f"{self.instamart_url}/search?custom_back=true&query={product_name}"
            print(f"Navigating to: {search_url}")
            driver.get(search_url)
            
            # Wait for dynamic content to load
            print("Waiting for page to load...")
            time.sleep(8)
            
            # Try to wait for product elements
            try:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                print("Page loaded successfully")
            except Exception as e:
                print(f"Wait timeout: {e}")
            
            # Get page source and parse
            page_source = driver.page_source
            print(f"Page source length: {len(page_source)} characters")
            
            # Save HTML for debugging
            with open('/tmp/swiggy_page.html', 'w', encoding='utf-8') as f:
                f.write(page_source)
            print("Saved page HTML to /tmp/swiggy_page.html for debugging")
            
            products = self._parse_html(page_source, product_name)
            print(f"Found {len(products)} products")
            
        except Exception as e:
            print(f"Selenium error: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            if driver:
                driver.quit()
                print("Chrome driver closed")
        
        return products
    
    def _parse_html(self, html: str, query: str) -> List[Dict[str, Any]]:
        """Parse HTML to extract product data from Swiggy Instamart"""
        products = []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # Swiggy also uses JavaScript/React - look for JSON data in script tags
            print("Looking for Swiggy product data...")
            script_tags = soup.find_all('script')
            
            # Try to find product data in script tags
            for script in script_tags:
                if script.string and ('product' in script.string.lower() or 'item' in script.string.lower()):
                    try:
                        products_from_json = self._extract_from_json(script.string, query)
                        if products_from_json:
                            products.extend(products_from_json)
                            print(f"✓ Found {len(products_from_json)} products from JSON data")
                    except Exception as e:
                        continue
            
            if products:
                return products[:10]
            
            # Fallback to HTML parsing
            print("JSON extraction failed, trying HTML parsing...")
            products = self._parse_html_fallback(soup, query)
                            
        except Exception as e:
            print(f"Parsing error: {str(e)}")
            import traceback
            traceback.print_exc()
        
        return products
    
    def _extract_from_json(self, script_content: str, query: str) -> List[Dict[str, Any]]:
        """Extract product data from Swiggy's JSON in script tags"""
        products = []
        
        try:
            # Swiggy might have different JSON structure than Zepto
            # Look for product-like patterns
            
            # Try to find price patterns with product names
            # This is a simplified approach - actual implementation may need refinement
            price_pattern = r'"price":\s*(\d+)'
            name_pattern = r'"name":\s*"([^"]+)"'
            
            # Find potential product objects
            # This is a placeholder - needs actual Swiggy structure discovery
            
        except Exception as e:
            print(f"Error extracting from Swiggy JSON: {e}")
        
        return products
    
    def _parse_html_fallback(self, soup, query: str) -> List[Dict[str, Any]]:
        """Fallback HTML parsing method"""
        products = []
        
        try:
            # Look for common product card patterns
            # Swiggy uses different class names than Zepto
            selectors = [
                soup.find_all('div', class_=re.compile(r'product|item', re.I)),
                soup.find_all('article'),
                soup.find_all('div', attrs={'data-testid': re.compile(r'product|item', re.I)}),
            ]
            
            for selector_result in selectors:
                if selector_result:
                    for card in selector_result[:10]:
                        product = self._extract_product_from_html(card)
                        if product:
                            products.append(product)
                    if products:
                        break
            
            # Look for price elements
            if not products:
                price_elements = soup.find_all(text=re.compile(r'₹\s*\d+'))
                print(f"Found {len(price_elements)} elements with ₹ symbol")
                
                for elem in price_elements[:10]:
                    parent = elem.find_parent(['div', 'article', 'section'])
                    if parent:
                        product = self._extract_product_from_html(parent)
                        if product:
                            products.append(product)
                            
        except Exception as e:
            print(f"Fallback parsing error: {e}")
        
        return products
    
    def _extract_product_from_html(self, card) -> Dict[str, Any]:
        """Extract product data from HTML element"""
        try:
            # Try to find product name
            name = None
            name_patterns = [
                card.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']),
                card.find('p', class_=re.compile(r'name|title', re.I)),
                card.find('div', class_=re.compile(r'name|title', re.I)),
                card.find('span', class_=re.compile(r'name|title', re.I)),
            ]
            
            for elem in name_patterns:
                if elem:
                    name = elem.get_text(strip=True)
                    if name and len(name) > 3:
                        break
            
            if not name:
                return None
            
            # Try to find price
            price = None
            original_price = None
            
            price_patterns = [
                card.find(class_=re.compile(r'price|amount', re.I)),
                card.find('span', text=re.compile(r'₹\s*\d+')),
                card.find('div', text=re.compile(r'₹\s*\d+')),
                card.find(text=re.compile(r'₹\s*\d+')),
            ]
            
            prices_found = []
            for elem in price_patterns:
                if elem:
                    text = elem.get_text(strip=True) if hasattr(elem, 'get_text') else str(elem)
                    price_matches = re.findall(r'₹\s*([\d,]+(?:\.\d+)?)', text)
                    for match in price_matches:
                        try:
                            price_val = float(match.replace(',', ''))
                            if 0 < price_val < 10000:
                                prices_found.append(price_val)
                        except:
                            pass
            
            if prices_found:
                prices_found = sorted(set(prices_found))
                price = prices_found[0]
                if len(prices_found) > 1:
                    original_price = prices_found[-1]
            
            if not price:
                return None
            
            # Calculate discount
            discount = None
            if original_price and original_price > price:
                discount_pct = int(((original_price - price) / original_price) * 100)
                discount = f"{discount_pct}% OFF"
            
            # Try to find image
            image_url = None
            img = card.find('img')
            if img:
                image_url = img.get('src') or img.get('data-src') or img.get('srcset', '').split(',')[0].split(' ')[0]
            
            # Try to find product link
            product_url = None
            link = card.find('a', href=True)
            if link:
                href = link.get('href')
                if href:
                    product_url = href if href.startswith('http') else f"{self.base_url}{href}"
            
            return {
                "name": name,
                "price": price,
                "original_price": original_price,
                "image_url": image_url,
                "product_url": product_url or f"{self.instamart_url}/search?query={name}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": discount
            }
            
        except Exception as e:
            print(f"Error extracting product: {str(e)}")
            return None
    
    def _get_mock_data(self, query: str) -> List[Dict[str, Any]]:
        """
        Return mock data for testing
        """
        return [
            {
                "name": f"{query.title()} - Fresh (1kg)",
                "price": 85.0,
                "original_price": 115.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "26% OFF"
            },
            {
                "name": f"Organic {query.title()} (500g)",
                "price": 52.0,
                "original_price": 65.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "20% OFF"
            },
            {
                "name": f"Premium {query.title()} Pack (750g)",
                "price": 128.0,
                "original_price": 145.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "12% OFF"
            },
            {
                "name": f"Amul {query.title()} Toned (1L)",
                "price": 60.0,
                "original_price": 66.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "9% OFF"
            },
            {
                "name": f"Mother Dairy {query.title()} Full Cream (500ml)",
                "price": 32.0,
                "original_price": 36.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "11% OFF"
            },
            {
                "name": f"Heritage {query.title()} Double Toned (1L)",
                "price": 56.0,
                "original_price": 62.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "10% OFF"
            },
            {
                "name": f"Nandini {query.title()} Good Life (500ml)",
                "price": 28.0,
                "original_price": 30.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "7% OFF"
            },
            {
                "name": f"Britannia {query.title()} Winkin' Cow (180ml)",
                "price": 18.0,
                "original_price": 20.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.instamart_url}/search?query={query}",
                "platform": "Swiggy Instamart",
                "in_stock": True,
                "discount": "10% OFF"
            }
        ]

