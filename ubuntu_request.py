import requests
import os
from urllib.parse import urlparse
import hashlib

def safe_filename(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        # Create a unique filename from URL hash
        filename = hashlib.md5(url.encode()).hexdigest()[:10] + ".jpg"
    return filename

def fetch_image(url):
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()
        
        # Check headers before downloading fully
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return
        
        filename = safe_filename(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Already exists, skipped: {filename}")
            return
        
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    os.makedirs("Fetched_Images", exist_ok=True)
    
    urls = input("Enter image URLs (separate with spaces): ").split()
    
    for url in urls:
        fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()