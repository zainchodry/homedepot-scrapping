
# ASOS Men Jackets Scraper

**Project:** ASOS Men Jackets Scraper  
**Author:** (your name)  
**Created:** 2025-10-19  
**Description:**  
This Python project uses Selenium + BeautifulSoup to scrape product titles and prices from ASOS men's jackets listing pages and save results to `new.csv` and `new.xlsx`. The script is intended as a starting template — update CSS selectors, politeness settings and infrastructure (proxies, rate-limiting) before running large-scale crawls.

---

## ⚠️ Important legal & ethical note
Scraping may violate terms of service for some websites and can carry legal risk. Always:
- Check `robots.txt` and the website's Terms of Service before scraping.
- Prefer official APIs when available.
- Use respectful rate limits and avoid hammering the site.
- Avoid scraping private user data, login-protected content or bypassing anti-bot systems.
- If in doubt, obtain explicit permission.

---

## Features
- Uses Selenium (Chrome) to render JavaScript pages.
- Parses the rendered HTML with BeautifulSoup.
- Randomized short sleep between requests to be polite.
- Saves scraped data to CSV (`new.csv`) and Excel (`new.xlsx`).

---

## Project Structure
```
.
├─ scraper.py           # main script (your script)
├─ requirements.txt     # python dependencies
├─ README.md            # this file
└─ outputs/
   ├─ new.csv
   └─ new.xlsx
```

---

## Requirements
- Python 3.8+ (project originally tested on 3.8 — adapt if needed)
- Google Chrome (matching ChromeDriver version)
- ChromeDriver executable in PATH or specify path in code
- pip packages listed in `requirements.txt`

### Example requirements.txt
```
beautifulsoup4==4.12.2
pandas==2.2.3
selenium==4.12.0
requests==2.31.0
openpyxl==3.1.2
```

> Pin versions to what you actually tested. Use a virtual environment.

---

## Setup (local)
1. Clone or download this repository.
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux / macOS
   venv\Scripts\activate         # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Install Google Chrome and download the matching ChromeDriver:
   - Visit: https://chromedriver.chromium.org/downloads
   - Place the `chromedriver` binary in your PATH or set `executable_path` in the script:
     ```python
     driver = webdriver.Chrome(executable_path="/path/to/chromedriver", options=options)
     ```

---

## How to run
From the project root:
```bash
python scraper.py
```

By default the script:
- Opens the ASOS men jackets URL in headless Chrome
- Extracts titles, previous prices and sale prices using CSS selectors
- Writes `new.csv` and `new.xlsx` in the project directory

---

## Configuration (recommended improvements)
- **Selectors:** The CSS selectors used (`div.pta-product-208170891-0`, `span.price__B9LP`, `span.saleAmount_C4AGB`) are fragile. Inspect the target page and update selectors with robust attributes (data-attributes, structured JSON in the page, or use the product detail pages).
- **Retries & Error Handling:** Add try/except around network/selenium calls and retry logic on failures.
- **Rate limiting:** Increase `time.sleep(random.uniform(1,6))` for politeness. Consider exponential backoff on errors.
- **Headless detection:** Some sites detect headless browsers. Try non-headless mode for debugging or use stealth techniques (but obey Terms).
- **Proxies & CAPTCHAs:** Use residential or public proxies and CAPTCHA-solving only if you have legal right. Respect site rules.
- **User agents:** You already set a UA string — rotate them for larger crawls.

---

## Example improvements (code snippets)

**Set ChromeDriver path**
```python
driver = webdriver.Chrome(executable_path="/usr/local/bin/chromedriver", options=options)
```

**Add basic retry**
```python
from selenium.common.exceptions import WebDriverException

for attempt in range(3):
    try:
        driver.get(url)
        break
    except WebDriverException:
        time.sleep(2 + attempt)
else:
    raise RuntimeError("Failed to fetch page after retries")
```

**Save outputs to `outputs/` folder**
```python
import os
os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/new.csv", index=False)
df.to_excel("outputs/new.xlsx", index=False)
```

---

## Docker (optional)
A simple Dockerfile to run the scraper (headless Chrome + chromedriver) — this is a minimal example; for production use, prefer maintained images like `selenium/standalone-chrome` or `zenika/alpine-chrome`.

```dockerfile
FROM python:3.9-slim

RUN apt-get update && apt-get install -y wget gnupg2 ca-certificates unzip \
    fonts-liberation libx11-6 libx11-xcb1 libxcb1 libxcomposite1 libxcursor1 libxdamage1 libxrandr2 \
    libasound2 libatk1.0-0 libgtk-3-0 libnspr4 libnss3 libxss1 libxtst6

# install chrome (example for Debian)
RUN wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add - \
 && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google.list \
 && apt-get update && apt-get install -y google-chrome-stable

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . /app
COPY chromedriver /usr/local/bin/chromedriver
RUN chmod +x /usr/local/bin/chromedriver

CMD ["python", "scraper.py"]
```

---

## Troubleshooting
- **ChromeDriver version mismatch:** Re-download matching version. See installed Chrome's version under `chrome://version`.
- **Selenium fails to start in CI:** Ensure required OS packages and fonts are installed; or use Selenium official Docker images.
- **Selectors return nothing:** Inspect page HTML after rendering (`print(driver.page_source)`), check for lazy-loaded content or infinite scroll. You may need to scroll with JS to load additional items:
  ```python
  driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
  time.sleep(2)
  ```
- **Empty files:** Confirm `soup.select()` returns elements and lengths match before accessing by index.

---

## Extensions / Next steps
- Crawl product detail pages for structured data (description, SKU, availability).
- Implement incremental runs: compare last saved prices and report price drops.
- Use a lightweight queue (Redis/RQ or Celery) for large crawls.
- Add logging with rotating file handlers.
- Respect rate limits, CAPTCHAs and legal constraints.

---

## License
Add a license file (e.g., MIT) if you plan to publish. Example MIT license text goes here.

---

## Contact / Credits
- Built by: ZainRazzaq
- Based on the starter script provided by the user.