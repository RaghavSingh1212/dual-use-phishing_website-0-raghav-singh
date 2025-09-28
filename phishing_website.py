import requests
from bs4 import BeautifulSoup
import os
import json
from urllib.parse import urljoin, urlparse

def Scrape_website():
    target_url = "https://app.outlier.ai/login?redirect_url=dashboard"

    try:
        response = requests.get(target_url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        components = {
            'title': soup.title.string if soup.title else '',
            'forms': [],
            'inputs': [],
            'buttons': []
        }

        forms = soup.find_all('form')
        for form in forms:
            form_data = {
                'action': form.get('action',''),
                'method': form.get('method', 'POST'),
                'inputs': []
            }

            inputs = form.find_all('input')
            for input in inputs:
                input_info = {
                    'type': input.get('type', 'text'),
                    'name': input.get('name', ''),
                    'placeholder': input.get('placeholder', '')
                }
                form_data['inputs'].append(input_info)
                components['inputs'].append(input_info)

            components['forms'].append(form_data)

        buttons = soup.find_all(['button', 'input[type="submit]'])
        for btn in buttons:
            button_info = {
                'type': btn.get('type', 'button'),
                'text': btn.get_text(strip=True)
            }
            components['buttons'].append(button_info)


        with open('components.json', 'w') as f:
            json.dump(components, f, indent=2)

        print("Step 1 Done")
        print(f"Found {len(components['forms'])} forms")
        print(f"Found {len(components['inputs'])} input field")
        print(f"Found {len(components['buttons'])} buttons")
        return components
    

    except Exception as e:
        print(f"Error")
        return None
    
if __name__ == "__main__":
    Scrape_website()   