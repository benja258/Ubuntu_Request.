import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract a filename from the URL or generate one if not present."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(content, save_dir):
    """Check if the downloaded image already exists by comparing hash values."""
    file_hash = hashlib.md5(content).hexdigest()
    for fname in os.listdir(save_dir):
        with open(os.path.join(save_dir, fname), "rb") as f:
            existing_hash = hashlib.md5(f.read()).hexdigest()
            if file_hash == existing_hash:
                return True
    return False

def fetch_image(url, save_dir="Fetched_Images"):
    """Fetch and save an image with Ubuntu spirit."""
    try:
        os.makedirs(save_dir, exist_ok=True)

        # Use headers to identify ourselves respectfully
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (+https://github.com/Ubuntu_Requests)"
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check important headers
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipping: {url} (not an image, got {content_type})")
            return

        # Avoid duplicates
        if is_duplicate(response.content, save_dir):
            print(f"✗ Duplicate detected, not saving {url}")
            return

        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
