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
import json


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
        
        # Use real scraping - extracts actual Zepto products from the page
        products = self._scrape_with_selenium(product_name)
        
        if not products:
            print("⚠️ Zepto scraping failed - no products found")
        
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
            print("Waiting for initial page load...")
            time.sleep(5)
            
            # Try to wait for product elements to appear
            try:
                # Wait for images to load (products have images)
                WebDriverWait(driver, 15).until(
                    EC.presence_of_element_located((By.TAG_NAME, "img"))
                )
                print("✓ Images loaded")
            except Exception as e:
                print(f"Wait timeout: {e}")
            
            # Additional wait for search results to fully render
            time.sleep(5)
            
            # Scroll down to trigger lazy loading
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
            
            # Scroll back to top
            driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(2)
            
            print("✓ Page fully loaded, attempting to extract products...")
            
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
            # Search directly in the HTML string for cardData
            # BeautifulSoup's script.string might not work for all Next.js scripts
            print("Looking for Next.js JSON data in raw HTML...")
            
            if 'cardData' in html:
                print("✓ Found cardData in HTML")
                products_from_json = self._extract_from_nextjs_json(html)
                if products_from_json:
                    products.extend(products_from_json)
                    print(f"✓ Extracted {len(products_from_json)} products from JSON")
            
            if products:
                return products[:10]  # Return first 10 products
            
            # Fallback to HTML parsing if JSON extraction fails
            print("JSON extraction failed, trying HTML parsing...")
            soup = BeautifulSoup(html, 'html.parser')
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
            # Skip preSearchData - it contains default/recommended products
            # Only extract from actual search results or product grids
            
            # Remove the preSearchData section to avoid extracting default products
            if 'preSearchData' in script_content:
                pre_start = script_content.find('preSearchData')
                pre_end = script_content.find(']', pre_start + 1000)  # Find end of preSearchData
                if pre_start > 0 and pre_end > pre_start:
                    # Skip this section
                    script_content = script_content[:pre_start] + script_content[pre_end+1:]
                    print("  Skipped preSearchData section")
            
            # The JSON in Next.js is often escaped with backslashes
            # Look for BOTH escaped and unescaped versions
            
            positions = []
            
            # Try both patterns: escaped \"cardData\": and regular "cardData":
            for search_term in ['\\"cardData\\":', '"cardData":']:
                start = 0
                while True:
                    pos = script_content.find(search_term, start)
                    if pos == -1:
                        break
                    positions.append(pos + len(search_term))
                    start = pos + 1
            
            print(f"  Found {len(positions)} cardData occurrences")
            
            if len(positions) == 0:
                return products
            
            for idx, pos in enumerate(positions[:20]):  # Limit to first 20 products
                try:
                    # Extract balanced JSON starting from this position
                    json_str = self._extract_balanced_json(script_content, pos)
                    
                    if json_str:
                        # The JSON might be escaped, try to unescape it
                        try:
                            # First try parsing as-is
                            data = json.loads(json_str)
                        except Exception as parse_err:
                            # If that fails, try unescaping first
                            try:
                                unescaped = json_str.replace('\\"', '"').replace('\\\\', '\\')
                                data = json.loads(unescaped)
                            except Exception as unescape_err:
                                if idx < 3:  # Only print errors for first 3
                                    print(f"    JSON parse failed for item {idx}: {str(parse_err)[:50]}")
                                    print(f"      Sample: {json_str[:100]}...")
                                continue
                        
                        product = self._parse_product_json(data)
                        if product:
                            products.append(product)
                            print(f"    ✓ Extracted product {len(products)}: {product['name'][:40]}")
                    else:
                        if idx < 3:
                            print(f"    Failed to extract balanced JSON for item {idx}")
                            
                except Exception as e:
                    if idx < 3:
                        print(f"    Error on item {idx}: {str(e)[:50]}")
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
    