import requests
import time

class PageLoadTimer:
    def __init__(self, url):
        self.url = url
    
    def get_load_time(self):
        try:
            start_time = time.time()
            response = requests.get(self.url)
            end_time = time.time()
            response.raise_for_status()
            load_time = end_time - start_time
            return round(load_time, 4)
        except requests.exceptions.RequestException as e:
            return f"Error accessing {self.url}: {e}"
        
websites = ["https://www.google.com", "https://www.ynet.co.il", "https://www.imdb.com"]

for site in websites:
    timer = PageLoadTimer(site)
    print(f"Load time for {site}: {timer.get_load_time()} seconds")
