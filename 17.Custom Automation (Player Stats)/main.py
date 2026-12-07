import smtplib
from email.mime.text import MIMEText
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
from dotenv import load_dotenv
load_dotenv()

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://cricket-player-statistics.onrender.com/player-statistics")

wait = WebDriverWait(driver,60)

search_box = wait.until(EC.presence_of_element_located((By.NAME,"player-name")))
print('Search found')
search_box.send_keys("Virat Kohli")

search_button = driver.find_element(By.CSS_SELECTOR,"form.search-form button")
search_button.click()

wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".stat-box")))
stat_boxes = driver.find_elements(By.CSS_SELECTOR, ".stat-box")
player_stats = {}

for box in stat_boxes:
    format_name = box.find_element(By.TAG_NAME, "h3").text.strip()
    lines = box.find_elements(By.TAG_NAME, "p")

    stats = {}
    for line in lines:
        label, _, value = line.text.partition(":")
        stats[label.strip().lower()] = int(value.strip())

    player_stats[format_name] = stats

print(player_stats)

body = "Virat Kohli stats:\n"
for format_name, statts in player_stats.items():
    body += f"{format_name}: Matches {statts['matches']}, Runs {statts['runs']}\n"

msg = MIMEText(body)
msg["Subject"] = "Cricket Stats Update"


APP_PASSWORD = os.environ.get("APP_PASSWORD")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login("shantanudalvi1010@gmail.com",APP_PASSWORD)
    server.send_message(msg,from_addr="shantanudalvi1010@gmail.com",to_addrs="shantanudalvi10102gmail.com")

print("Email sent")
driver.quit()
