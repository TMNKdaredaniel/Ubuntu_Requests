import requests
import os
from urllib.parse import urlparse

MAX_FILE_SIZE = 10 * 1024 * 1024

def download_image(url):   
    try:
               
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        
        content_type = response.headers.get ("Content-Type", "")
        if content_type not in ("images/gif", "image/png"):
            print(f"X Skipped (not an image) {url}")
            return
        
        content_length = response.headers.get ("Content-Length", None)
        if content_length:
            try:
                content_length = int(content_length)
                if content_length > MAX_FILE_SIZE:
                    print(f"X Skipped (file too large): {url}")
                    return
            except ValueError:
                print(f"X Skipped (content length Not Valid): {url}")
                return
            
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        file_path = os.path.join("Fetched_Images", filename)
        base, ext = os.path.splitext(file_path)
        counter = 1
        while os.path.exists(file_path):
            file_path = f"{base}({counter}){ext}"
            counter += 1
        
        # saving the image
        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8000):
                 f.write(chunk)
            
        print(f"✓ Fetching: {filename} was a success")
        print(f"✓ Image saved to {file_path}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Error Fetching URL: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Get URL from user
    url = input("Please enter the URL of image, separated by commas: ").strip(",")
    for url in url.split(","):
        url = url.strip()
        if url:
            download_image(url)

if __name__ == "__main__":
    main()
