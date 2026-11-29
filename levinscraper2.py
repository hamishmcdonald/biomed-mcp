import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import os
import PyPDF2
import io
import time
import random

def download_and_process_content(url, visited_urls=None):
    if visited_urls is None:
        visited_urls = set()
    
    if url in visited_urls:
        return
    
    visited_urls.add(url)
    
    try:
        # Parse URL to check if it's valid
        parsed_url = urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            print(f"Skipping invalid URL: {url}")
            return
            
        # Add a small delay to avoid overwhelming the server
        time.sleep(random.uniform(1, 3))
        
        # Send HTTP request with browser-like headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
            'Referer': 'https://drmichaellevin.org/',
        }
        response = requests.get(url, headers=headers, timeout=10)
        
        # Handle different status codes
        if response.status_code == 404:
            print(f"Page not found (404): {url}")
            return
        elif response.status_code == 403:
            print(f"Access forbidden (403): {url}")
            return
        
        response.raise_for_status()
        
        # Check content type to ensure it's HTML
        content_type = response.headers.get('Content-Type', '').lower()
        if 'text/html' not in content_type:
            print(f"Skipping non-HTML content: {url}")
            return
        
        # Create BeautifulSoup object
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract text content
        text_content = soup.get_text()
        
        # Save text content
        filename = url.split('/')[-1]
        if not filename:
            filename = 'index'
        # Make filename safe for filesystem
        filename = "".join([c for c in filename if c.isalpha() or c.isdigit() or c in '-_.']).rstrip()
        if not filename:
            filename = 'page_' + str(hash(url) % 10000)
        
        with open(f'scraped_content/{filename}.txt', 'w', encoding='utf-8') as f:
            f.write(text_content)
        
        # Find and process PDF links
        pdf_links = [link.get('href') for link in soup.find_all('a') if link.get('href', '') and link.get('href', '').lower().endswith('.pdf')]
        for pdf_link in pdf_links:
            absolute_pdf_url = urljoin(url, pdf_link)
            process_pdf(absolute_pdf_url)
        
        # Find and follow other links within the same domain
        links = soup.find_all('a')
        for link in links:
            href = link.get('href')
            if href:
                # Skip fragment links and javascript
                if href.startswith('#') or href.startswith('javascript:'):
                    continue
                    
                absolute_url = urljoin(url, href)
                # Only follow links to the same domain
                if 'drmichaellevin.org' in absolute_url and absolute_url not in visited_urls:
                    download_and_process_content(absolute_url, visited_urls)
                    
    except requests.exceptions.RequestException as e:
        print(f"Request error for {url}: {str(e)}")
    except Exception as e:
        print(f"Error processing {url}: {str(e)}")

def process_pdf(pdf_url):
    try:
        # Add a small delay
        time.sleep(random.uniform(1, 2))
        
        # Download PDF with headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/pdf,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
            'Referer': 'https://drmichaellevin.org/',
        }
        response = requests.get(pdf_url, headers=headers, timeout=15)
        
        # Handle different status codes
        if response.status_code == 404:
            print(f"PDF not found (404): {pdf_url}")
            return
        elif response.status_code == 403:
            print(f"Access to PDF forbidden (403): {pdf_url}")
            return
            
        response.raise_for_status()
        
        # Check if it's actually a PDF
        content_type = response.headers.get('Content-Type', '').lower()
        if 'application/pdf' not in content_type:
            print(f"Not a PDF file: {pdf_url}")
            return
        
        # Read PDF content
        pdf_file = io.BytesIO(response.content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extract text from PDF
        text_content = ""
        for page in pdf_reader.pages:
            text_content += page.extract_text()
        
        # Save text content
        filename = pdf_url.split('/')[-1].replace('.pdf', '')
        # Make filename safe for filesystem
        filename = "".join([c for c in filename if c.isalpha() or c.isdigit() or c in '-_.']).rstrip()
        if not filename:
            filename = 'pdf_' + str(hash(pdf_url) % 10000)
            
        with open(f'scraped_content/{filename}.txt', 'w', encoding='utf-8') as f:
            f.write(text_content)
            
    except requests.exceptions.RequestException as e:
        print(f"Request error for PDF {pdf_url}: {str(e)}")
    except Exception as e:
        print(f"Error processing PDF {pdf_url}: {str(e)}")

# Create directory for scraped content
if not os.path.exists('scraped_content'):
    os.makedirs('scraped_content')

# Start scraping from the main URL
base_url = 'https://drmichaellevin.org'
download_and_process_content(base_url)
