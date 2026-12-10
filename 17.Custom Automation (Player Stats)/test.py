from selenium import webdriver

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://cricket-player-statistics.onrender.com/player-statistics")

print("Title:", driver.title)
print("URL:", driver.current_url)
print(" first 1500 characters of the page ")
print(driver.page_source[:1500])