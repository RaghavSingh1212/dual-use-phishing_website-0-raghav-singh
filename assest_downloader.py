import requests
from bs4 import BeautifulSoup
import os
import json
from urllib.parse import urljoin, urlparse

def assest():
    target_url = "https://app.outlier.ai/login?redirect_url=dashboard"

    

    try:
        response = requests.get(target_url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        os.makedirs('static/css', exist_ok = True)
        os.makedirs('static/js', exist_ok = True)
        os.makedirs('static/images', exist_ok = True)

        download_files = []



        css_links = soup.find_all('link', rel = 'stylesheet')
        for link in css_links:
            href = link.get('href')
            if href:
                css_url = urljoin(target_url, href)
                if download_file(css_url, 'static/css'):
                    download_files.append(f"CSS: {os.path.basename(href)}")


        
        js_scripts = soup.find_all('script', src=True)
        for script in js_scripts:
            src = script.get('src')
            if src:
                js_url = urljoin(target_url, src)
                if download_file(js_url, 'static/js'):
                    download_files.append(f"JS: {os.path.basename(src)}")


        images = soup.find_all('img', src=True)
        for img in images:
            src = img.get('src')
            if src:
                img_url = urljoin(target_url, src)
                if download_file(img_url, 'static/images'):
                    download_files.append(f"IMAGE: {os.path.basename(src)}")


        with open('assets_downloaded.json', 'w') as f:
            json.dump(download_files, f, indent=2)
            print("Step 2 Done")
            print(f"Downloaded {len(download_files)} files")
            for file in download_files:
                print(f" {file}")
            return download_files
        
    except Exception as e:
        print("Error")
        return None
    
def download_file(url, directory):
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

    
        filename = os.path.basename(urlparse(url).path)
        if not filename or '.' not in filename:
            filename = f"assest_{hash(url)}"

        filepath = os.path.join(directory, filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)


        return True

    except Exception as e:
        print(f"Failed")
        return False

if __name__ == "__main__":
    assest()