import os
import requests
from urllib.parse import urlparse
from uuid import uuid4

def get_filename_from_url(url):
    parsed = urlparse(url)
    name = os.path.basename(parsed.path).split('?')[0]
    return name if name and '.' in name else f'image_{uuid4().hex}.jpg'

def is_image_content(headers):
    content_type = headers.get('Content-Type', '')
    return content_type.startswith('image/')

def already_downloaded(filename):
    return os.path.exists(os.path.join("Fetched_Images", filename))

def fetch_image(url):
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        if not is_image_content(response.headers):
            print(f"⚠️ Skipped: Content at {url} is not an image.")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        if already_downloaded(filename):
            print(f"🔁 Skipped: '{filename}' already exists.")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Error saving image from {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("https://in.pinterest.com/pin/redirect-video--1266706139294745/, https://in.pinterest.com/pin/beautiful-moments-video--77827899807858945/:\n").split(',')
    for url in map(str.strip, urls):
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
