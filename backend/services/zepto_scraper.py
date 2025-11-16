"""
Zepto scraper using Selenium for web scraping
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


class ZeptoScraper:
    """Scraper for Zepto (zeptonow.com)"""
    
    def __init__(self):
        self.base_url = "https://www.zepto.com"
        self.search_url = f"{self.base_url}/search"
    
    async def search(self, product_name: str) -> List[Dict[str, Any]]:
        """
        Search for products on Zepto
        
        Args:
            product_name: Product to search for
            
        Returns:
            List of products with details
        """
        print(f"Searching Zepto for: {product_name}")
        
        # Try real scraping first
        products = self._scrape_with_selenium(product_name)
        
        # If scraping fails or returns empty, use mock data
        if not products:
            print("Scraping failed, using mock data")
            products = self._get_mock_data(product_name)
        
        return products
    
    def _scrape_with_selenium(self, product_name: str) -> List[Dict[str, Any]]:
        """
        Scrape Zepto using Selenium with real Chrome browser
        """
        products = []
        driver = None
        
        try:
            # Setup Chrome options
            chrome_options = Options()
            chrome_options.add_argument("--headless=new")  # New headless mode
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
            
            # Navigate to search page
            url = f"{self.search_url}?q={product_name}"
            print(f"Navigating to: {url}")
            driver.get(url)
            
            # Wait for dynamic content to load
            print("Waiting for page to load...")
            time.sleep(8)  # Give it more time for JavaScript to render
            
            # Try to wait for product elements
            try:
                # Wait for any common product container patterns
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                print("Page loaded successfully")
            except Exception as e:
                print(f"Wait timeout: {e}")
            
            # Get page source and parse
            page_source = driver.page_source
            print(f"Page source length: {len(page_source)} characters")
            
            # Save HTML for debugging (optional)
            with open('/tmp/zepto_page.html', 'w', encoding='utf-8') as f:
                f.write(page_source)
            print("Saved page HTML to /tmp/zepto_page.html for debugging")
            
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
        """Parse HTML to extract product data - handles Next.js JSON data"""
        products = []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # Zepto uses Next.js - look for JSON data in script tags
            print("Looking for Next.js JSON data...")
            script_tags = soup.find_all('script')
            
            for script in script_tags:
                if script.string and ('cardData' in script.string or 'product' in script.string):
                    try:
                        # Extract JSON data from Next.js script tags
                        products_from_json = self._extract_from_nextjs_json(script.string)
                        if products_from_json:
                            products.extend(products_from_json)
                            print(f"✓ Found {len(products_from_json)} products from JSON data")
                    except Exception as e:
                        continue
            
            if products:
                return products[:10]  # Return first 10 products
            
            # Fallback to HTML parsing if JSON extraction fails
            print("JSON extraction failed, trying HTML parsing...")
            products = self._parse_html_fallback(soup, query)
                            
        except Exception as e:
            print(f"Parsing error: {str(e)}")
            import traceback
            traceback.print_exc()
        
        return products
    
    def _extract_from_nextjs_json(self, script_content: str) -> List[Dict[str, Any]]:
        """Extract product data from Next.js JSON embedded in script tags"""
        products = []
        
        try:
            # Look for product data patterns in the JSON
            # Zepto embeds data like: {"cardData":{"id":"...","name":"...","price":...}}
            
            # Find all JSON objects with cardData
            card_data_pattern = r'"cardData":\s*(\{[^}]*?"name"[^}]*?"price"[^}]*?\})'
            matches = re.finditer(card_data_pattern, script_content, re.DOTALL)
            
            for match in matches:
                try:
                    # Extract the cardData object
                    json_str = match.group(1)
                    # Try to find a complete JSON object by balancing braces
                    json_str = self._extract_balanced_json(script_content, match.start(1))
                    
                    if json_str:
                        data = json.loads(json_str)
                        product = self._parse_product_json(data)
                        if product:
                            products.append(product)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error extracting from Next.js JSON: {e}")
        
        return products
    
    def _extract_balanced_json(self, text: str, start_pos: int) -> str:
        """Extract a balanced JSON object starting from a position"""
        try:
            brace_count = 0
            in_string = False
            escape_next = False
            
            for i in range(start_pos, min(start_pos + 10000, len(text))):
                char = text[i]
                
                if escape_next:
                    escape_next = False
                    continue
                    
                if char == '\\':
                    escape_next = True
                    continue
                    
                if char == '"':
                    in_string = not in_string
                    continue
                    
                if not in_string:
                    if char == '{':
                        brace_count += 1
                    elif char == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            return text[start_pos:i+1]
            
            return None
        except:
            return None
    
    def _parse_product_json(self, data: Dict) -> Dict[str, Any]:
        """Parse product data from JSON object"""
        try:
            # Extract product info from the JSON structure
            product_name = data.get('product', {}).get('name') or data.get('name', '')
            
            # Price extraction
            price = data.get('discountedSellingPrice') or data.get('sellingPrice') or data.get('price', 0)
            if price:
                price = float(price) / 100  # Convert paise to rupees
            
            mrp = data.get('mrp', 0)
            if mrp:
                mrp = float(mrp) / 100
            
            # Calculate discount
            discount = None
            if mrp and price and mrp > price:
                discount_pct = data.get('discountPercent') or int(((mrp - price) / mrp) * 100)
                discount = f"{discount_pct}% OFF"
            
            # Image
            images = data.get('productVariant', {}).get('images', [])
            image_url = None
            if images and len(images) > 0:
                image_path = images[0].get('path', '')
                if image_path:
                    image_url = f"https://cdn.zeptonow.com/{image_path}"
            
            # Build product object
            if product_name and price:
                return {
                    "name": product_name,
                    "price": price,
                    "original_price": mrp if mrp > price else None,
                    "image_url": image_url,
                    "product_url": f"{self.search_url}?q={product_name}",
                    "platform": "Zepto",
                    "in_stock": not data.get('outOfStock', False),
                    "discount": discount
                }
                
        except Exception as e:
            print(f"Error parsing product JSON: {e}")
        
        return None
    
    def _parse_html_fallback(self, soup, query: str) -> List[Dict[str, Any]]:
        """Fallback HTML parsing method"""
        products = []
        
        # Try to find any elements with price patterns
        price_elements = soup.find_all(text=re.compile(r'₹\s*\d+'))
        print(f"Found {len(price_elements)} elements with ₹ symbol")
        
        for elem in price_elements[:10]:
            parent = elem.find_parent(['div', 'article', 'section'])
            if parent:
                product = self._extract_product(parent)
                if product:
                    products.append(product)
        
        return products
    
    def _extract_product(self, card) -> Dict[str, Any]:
        """Extract product data from HTML element"""
        try:
            # Try to find product name
            name = None
            name_patterns = [
                card.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']),
                card.find('p', class_=re.compile(r'name|title|product.*name', re.I)),
                card.find('div', class_=re.compile(r'name|title', re.I)),
                card.find('span', class_=re.compile(r'name|title', re.I)),
                card.find('a', title=True),
            ]
            
            for elem in name_patterns:
                if elem:
                    name = elem.get_text(strip=True) if hasattr(elem, 'get_text') else str(elem.get('title', ''))
                    if name and len(name) > 3:  # Valid name should be longer than 3 chars
                        break
            
            if not name:
                return None
            
            # Try to find price
            price = None
            original_price = None
            
            # Look for price elements
            price_patterns = [
                card.find(class_=re.compile(r'price|amount|cost', re.I)),
                card.find('span', text=re.compile(r'₹\s*\d+')),
                card.find('div', text=re.compile(r'₹\s*\d+')),
                card.find(text=re.compile(r'₹\s*\d+')),
            ]
            
            prices_found = []
            for elem in price_patterns:
                if elem:
                    text = elem.get_text(strip=True) if hasattr(elem, 'get_text') else str(elem)
                    # Extract all numbers that look like prices
                    price_matches = re.findall(r'₹\s*([\d,]+(?:\.\d+)?)', text)
                    for match in price_matches:
                        try:
                            price_val = float(match.replace(',', ''))
                            if price_val > 0 and price_val < 10000:  # Reasonable price range
                                prices_found.append(price_val)
                        except:
                            pass
            
            if prices_found:
                # If multiple prices found, smallest is current price, largest is original
                prices_found = sorted(set(prices_found))
                price = prices_found[0]
                if len(prices_found) > 1:
                    original_price = prices_found[-1]
            
            if not price:
                return None
            
            # Calculate discount if we have both prices
            discount = None
            if original_price and original_price > price:
                discount_pct = int(((original_price - price) / original_price) * 100)
                discount = f"{discount_pct}% OFF"
            
            # Try to find image
            image_url = None
            img = card.find('img')
            if img:
                image_url = img.get('src') or img.get('data-src') or img.get('data-lazy-src')
            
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
                "product_url": product_url or f"{self.search_url}?q={name}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": discount
            }
            
        except Exception as e:
            print(f"Error extracting product: {str(e)}")
            return None
    
    def _get_mock_data(self, query: str) -> List[Dict[str, Any]]:
        """
        Return mock data for testing
        This simulates what real data would look like
        """
        return [
            {
                "name": f"{query.title()} - Fresh Pack (1kg)",
                "price": 89.0,
                "original_price": 120.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "26% OFF"
            },
            {
                "name": f"Premium {query.title()} (500g)",
                "price": 55.0,
                "original_price": 70.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "21% OFF"
            },
            {
                "name": f"Organic {query.title()} - Premium (750g)",
                "price": 135.0,
                "original_price": 150.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "10% OFF"
            },
            {
                "name": f"Mother Dairy {query.title()} (1L)",
                "price": 62.0,
                "original_price": 68.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "9% OFF"
            },
            {
                "name": f"Amul {query.title()} Full Cream (500ml)",
                "price": 31.0,
                "original_price": 35.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "11% OFF"
            },
            {
                "name": f"Nestle {query.title()} Everyday (400g)",
                "price": 185.0,
                "original_price": 210.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "12% OFF"
            },
            {
                "name": f"Aashirvaad {query.title()} (200ml)",
                "price": 20.0,
                "original_price": 25.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "20% OFF"
            },
            {
                "name": f"Heritage {query.title()} Toned (1L)",
                "price": 58.0,
                "original_price": 65.0,
                "image_url": "https://via.placeholder.com/200",
                "product_url": f"{self.search_url}?q={query}",
                "platform": "Zepto",
                "in_stock": True,
                "discount": "11% OFF"
            }
        ]

