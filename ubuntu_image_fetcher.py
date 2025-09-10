import os
import requests
from urllib.parse import urlparse
import hashlib

"""
Ubuntu-Inspired Image Fetcher
Author: Gardash Bey
Date: September 10, 2025

"A person is a person through other persons." - Ubuntu philosophy

This script connects you to the global community by respectfully fetching and organizing shared images from the web.
"""

# Ubuntu Principle: Community & Sharing
def fetch_images():
    print("Ubuntu Image Fetcher\n")
    print("Enter image URLs (one per line). Enter a blank line to finish:")
    urls = []
    while True:
        url = input().strip()
        if not url:
            break
        urls.append(url)

    if not urls:
        print("No URLs provided. Exiting. As Ubuntu teaches, we thrive together!")
        return

    # Ubuntu Principle: Practicality
    save_dir = "Fetched_Images"
    print(f"\nImages will be saved in the '{save_dir}' directory.")
    os.makedirs(save_dir, exist_ok=True)

    # Track hashes to prevent duplicates
    existing_hashes = set()
    for fname in os.listdir(save_dir):
        fpath = os.path.join(save_dir, fname)
        if os.path.isfile(fpath):
            try:
                with open(fpath, 'rb') as f:
                    file_hash = hashlib.sha256(f.read()).hexdigest()
                    existing_hashes.add(file_hash)
            except Exception:
                continue

    for url in urls:
        print(f"\nProcessing: {url}")
        # Security precaution: Only allow http(s) URLs
        if not url.lower().startswith(('http://', 'https://')):
            print("[Respect] Skipping non-http(s) URL. We connect safely with the world.")
            continue

        try:
            # Use a user-agent header to be a good web citizen
            headers = {'User-Agent': 'UbuntuImageFetcher/1.0'}
            response = requests.get(url, stream=True, timeout=10, headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"[Respect] Error fetching the image: {e}. We honor all connections, even those that fail.")
            continue

        # Check important HTTP headers
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"[Respect] Skipping non-image content (Content-Type: {content_type}). We value only images for this community.")
            continue
        content_length = response.headers.get('Content-Length')
        if content_length and int(content_length) > 10*1024*1024:
            print("[Respect] Skipping very large image (>10MB). Let's be mindful of resources.")
            continue

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or '.' not in filename:
            ext = content_type.split('/')[-1] if '/' in content_type else 'jpg'
            filename = f"downloaded_image.{ext}"
        save_path = os.path.join(save_dir, filename)

        # Download image to memory to check for duplicates
        try:
            image_data = b''
            for chunk in response.iter_content(1024):
                image_data += chunk
            image_hash = hashlib.sha256(image_data).hexdigest()
            if image_hash in existing_hashes:
                print("[Sharing] Duplicate image detected. This image is already part of our collection.")
                continue
            # Save the image in binary mode
            with open(save_path, "wb") as f:
                f.write(image_data)
            existing_hashes.add(image_hash)
            print(f"[Community] Image saved to {save_path}. Together, our collection grows!")
        except Exception as e:
            print(f"[Respect] Error saving the image: {e}. We learn from every attempt.")

if __name__ == "__main__":
    fetch_images()
