import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import PyPDF2
import io
import re

def scrape_publication_pages():
    """Scrapes external links from main publication pages"""
    publication_urls = [
        'https://drmichaellevin.org/publications/',
        'https://drmichaellevin.org/publications/editorials.html',
        'https://drmichaellevin.org/publications/sciforpublic.html', 
        'https://drmichaellevin.org/publications/preprints.html',
        'https://drmichaellevin.org/publications/popular.html'
    ]
    
    external_links = set()
    for url in publication_urls:
        try:
            links = get_external_links(url)
            external_links.update(links)
        except Exception as e:
            print(f"Error scraping {url}: {str(e)}")
            
    process_external_links(external_links)

def get_external_links(url):
    """Extracts external links from a given URL"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        external_links = set()
        for link in soup.find_all('a'):
            href = link.get('href')
            if href and not href.startswith(('https://drmichaellevin.org', '#', '/')):
                external_links.add(href)
                
        return external_links
        
    except Exception as e:
        print(f"Error getting external links from {url}: {str(e)}")
        return set()

def process_external_links(links):
    """Processes collection of external links"""
    if not os.path.exists('external_content'):
        os.makedirs('external_content')
        
    failed_links = []
    for link in links:
        try:
            if link.lower().endswith('.pdf'):
                if save_pdf_content(link):
                    print(f"Successfully processed PDF: {link}")
                else:
                    failed_links.append(link)
            else:
                if save_webpage_content(link):
                    print(f"Successfully processed webpage: {link}")
                else:
                    failed_links.append(link)
        except Exception:
            failed_links.append(link)
            
    # Save failed links to file
    with open('failed_links.txt', 'w') as f:
        for link in failed_links:
            f.write(f"{link}\n")

def save_pdf_content(url):
    """Downloads and extracts text from PDF"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/pdf,*/*;q=0.8'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        if 'application/pdf' not in response.headers.get('Content-Type', '').lower():
            print(f"Not a PDF file: {url}")
            return False
            
        pdf_file = io.BytesIO(response.content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        text_content = ""
        for page in pdf_reader.pages:
            text_content += page.extract_text()
            
        # Clean and save content
        return clean_and_save_content(url, text_content)
        
    except Exception as e:
        print(f"Error saving PDF {url}: {str(e)}")
        return False

def save_webpage_content(url):
    """Extracts and saves relevant content from webpage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract headers and paragraphs
        content = []
        for tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p']):
            text = tag.get_text().strip()
            if text:
                content.append(text)
                
        text_content = '\n\n'.join(content)
        
        # Clean and save content
        return clean_and_save_content(url, text_content)
        
    except Exception as e:
        print(f"Error saving webpage {url}: {str(e)}")
        return False

def clean_and_save_content(url, content):
    """Cleans and saves text content to file"""
    try:
        # Clean content
        content = re.sub(r'\s+', ' ', content).strip()
        content = re.sub(r'\n\s*\n', '\n\n', content)
        
        # Generate filename from URL
        filename = url.split('/')[-1].split('?')[0]
        filename = re.sub(r'[^\w\-_.]', '_', filename)
        if not filename:
            filename = 'page_' + str(hash(url) % 10000)
        if not filename.endswith('.txt'):
            filename += '.txt'
            
        # Save content
        filepath = os.path.join('external_content', filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        return True
            
    except Exception as e:
        print(f"Error saving content for {url}: {str(e)}")
        return False

if __name__ == '__main__':
    scrape_publication_pages()
