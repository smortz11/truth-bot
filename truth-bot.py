import re
import hashlib
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

# Load creds from .env
load_dotenv()
FROM_EMAIL = os.getenv("FROM_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
TO_SMS = os.getenv("TO_SMS")

# Keywords to search for
KEYWORDS = ['stock', 'market', 'NASDAQ', 'Dow', 'S&P', 'shares', 'invest', 'economy', 'buy', 'tariff', 'tariffs', 'sell', 'sells']
SEEN_FILE = "seen.txt"

# Open file containing post hashes
try:
    with open(SEEN_FILE, "r") as f:
        seen_hashes = set(line.strip() for line in f)
except FileNotFoundError:
    seen_hashes = set()

# Loads Selenium in headless mode (no window to preview)
options = Options()
options.headless = True
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

# Start Chrome with Selenium 4
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

try:
    # URL pointing to Donald Trump's Truth Social account
    driver.get("https://truthsocial.com/@realDonaldTrump")

    # Wait 20s until one post appears on page. If no post, TimeoutException
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div[class*='status'] div[class*='content']"))
    )

    # Find every div that has "status" class, and inside that, find a div with "content" status
    post_elements = driver.find_elements(By.CSS_SELECTOR, "div[class*='status'] div[class*='content']")

    # Remove whitespace from visible text if post isn't empty
    texts = [post.text.strip() for post in post_elements if post.text.strip()]

    new_hashes = set()

    for text in texts:

        # Hash the post for storage
        post_hash = hashlib.sha256(text.encode()).hexdigest()

        if post_hash in seen_hashes or post_hash in new_hashes:
            # Already processed post before
            continue

        # If new, add hash to file
        new_hashes.add(post_hash)

        # If the post contains any of the keywords
        if any(re.search(rf'\b{re.escape(word)}\b', text, re.IGNORECASE) for word in KEYWORDS):


            # Send email to cell gateway, enabling SMS sending
            def send_sms(body):
                msg = MIMEText(body)
                msg['From'] = FROM_EMAIL
                msg['To'] = TO_SMS
                msg['Subject'] = "Trump Alert"

                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                    server.login(FROM_EMAIL, APP_PASSWORD)
                    server.sendmail(FROM_EMAIL, TO_SMS, msg.as_string())

            # Print text for easy debugging
            print(text)

            # Send only the first 150 chars of the message as to not hit char limit
            send_sms(text[:150])

    # Save all newly seen hashes
    if new_hashes:
        with open(SEEN_FILE, "a") as f:
            for h in new_hashes:
                f.write(h + "\n")

finally:
    driver.quit()
