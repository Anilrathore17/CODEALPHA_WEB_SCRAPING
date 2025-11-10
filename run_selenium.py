from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# --- Setup Chrome Options ---
# This setup is recommended for modern Selenium
chrome_options = Options()
# 'headless' runs the browser in the background (no window pops up)
# Comment out the line below if you want to see the browser window
# chrome_options.add_argument("--headless") 
chrome_options.add_argument("--no-sandbox") # Bypasses OS security model, (often needed in Linux)
chrome_options.add_argument("--disable-dev-shm-usage") # Overcomes limited resource problems

# Selenium's 'Service' object will automatically download and manage 
# the correct version of chromedriver for your installed Chrome browser.
service = Service() 

# --- Initialize the WebDriver ---
try:
    print("Starting the browser...")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Define the URL to visit
    url = 'https://net20.cc/movies'
    
    # 1. Open the webpage
    print(f"Navigating to {url}...")
    driver.get(url)
    
    # Wait for 2 seconds to ensure the page is fully loaded (optional)
    time.sleep(2)
    
    # 2. Find an element on the page
    # We will find the <h1> (heading) tag.
    # 'By.TAG_NAME' tells Selenium to look for an HTML tag.
    print("Finding the main heading (h1)...")
    heading_element = driver.find_element(By.TAG_NAME, 'h1')
    
    # 3. Get the text from the element
    heading_text = heading_element.text
    
    # 4. Print the result
    print(f"\nSUCCESS!")
    print(f"The heading text on the page is: '{heading_text}'")

except Exception as e:
    print(f"\nAn error occurred: {e}")

finally:
    # 5. Close the browser
    # This is important to free up resources.
    if 'driver' in locals():
        print("Closing the browser...")
        driver.quit()