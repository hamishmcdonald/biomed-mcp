import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import PyPDF2
import io

def download_and_process_content(url, visited_urls=None):
    if visited_urls is None:
        visited_urls = set()
    
    if url in visited_urls:
        return
    
    visited_urls.add(url)
    
    try:
        # Send HTTP request with browser-like headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        # Create BeautifulSoup object
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract text content
        text_content = soup.get_text()
        
        # Save text content
        filename = url.split('/')[-1]
        if not filename:
            filename = 'index'
        
        with open(f'scraped_content2/{filename}.txt', 'w', encoding='utf-8') as f:
            f.write(text_content)
        
        # Find and process PDF links
        pdf_links = [link.get('href') for link in soup.find_all('a') if link.get('href', '').lower().endswith('.pdf')]
        for pdf_link in pdf_links:
            absolute_pdf_url = urljoin(url, pdf_link)
            process_pdf(absolute_pdf_url)
        
        # Find and follow other links within the same domain
        links = soup.find_all('a')
        for link in links:
            href = link.get('href')
            if href:
                absolute_url = urljoin(url, href)
                if 'drmichaellevin.org' in absolute_url and absolute_url not in visited_urls:
                    download_and_process_content(absolute_url, visited_urls)
                    
    except Exception as e:
        print(f"Error processing {url}: {str(e)}")

def process_pdf(pdf_url):
    try:
        # Download PDF with headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/pdf,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        }
        response = requests.get(pdf_url, headers=headers)
        response.raise_for_status()
        
        # Read PDF content
        pdf_file = io.BytesIO(response.content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extract text from PDF
        text_content = ""
        for page in pdf_reader.pages:
            text_content += page.extract_text()
        
        # Save text content
        filename = pdf_url.split('/')[-1].replace('.pdf', '')
        with open(f'scraped_content2/{filename}.txt', 'w', encoding='utf-8') as f:
            f.write(text_content)
            
    except Exception as e:
        print(f"Error processing PDF {pdf_url}: {str(e)}")

# Create directory for scraped content
if not os.path.exists('scraped_content2'):
    os.makedirs('scraped_content2')

# Start scraping from the main URL
base_url = 'https://drmichaellevin.org'
download_and_process_content(base_url)

