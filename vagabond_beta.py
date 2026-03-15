import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def download_vagabond_chapter(chapter_number):
    # Setup the directory
    base_folder = "Vagabond_Manga"
    chapter_folder = os.path.join(base_folder, f"Chapter_{chapter_number}")
    
    if not os.path.exists(chapter_folder):
        os.makedirs(chapter_folder)
        print(f"[*] Created folder: {chapter_folder}")

    # The Target URL
    url = f"https://mangavagabond.com/vagabond-chapter-{chapter_number}/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    print(f"[*] Scraping {url}...")
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        # Most manga sites wrap images in a specific container or just <img> tags
        # We look for all images; we'll filter out small icons later
        images = soup.find_all('img')
        
        count = 1
        for img in images:
            img_url = img.get('src') or img.get('data-src') # Some sites lazy-load
            
            if not img_url:
                continue

            # Ensure we have a full URL
            img_url = urljoin(url, img_url)

            # Filtering: Skip logos or tiny UI icons (usually < 10kb)
            # Or look for keywords in the URL that suggest it's a manga page
            if "logo" in img_url.lower() or "avatar" in img_url.lower():
                continue

            try:
                img_data = requests.get(img_url, headers=headers).content
                filename = f"page_{count:03d}.jpg"
                file_path = os.path.join(chapter_folder, filename)
                
                with open(file_path, 'wb') as f:
                    f.write(img_data)
                
                print(f"[+] Downloaded: {filename}")
                count += 1
            except Exception as e:
                print(f"[!] Failed to download {img_url}: {e}")

        print(f"\n[!] Done. Chapter {chapter_number} is ready for offline viewing.")

    except Exception as e:
        print(f"[X] Critical Error: {e}")

# Beta Test: Chapter 141
if __name__ == "__main__":
    download_vagabond_chapter(141)