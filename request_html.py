import requests
from bs4 import BeautifulSoup

url = 'https://net20.cc/movies'

try:
    response = requests.get(url)

    if response.status_code == 200:
        # Pass the HTML content to BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find the first <h1> tag on the page
        title = soup.find('h1')
        
        # Print the text inside the <h1> tag
        if title:
            print(f"The page title is: {title.text}")
        else:
            print("No <h1> tag found.")
            
    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")