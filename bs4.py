from bs4 import BeautifulSoup

# Define the name of the HTML file
html_file_name = 'index.html'

try:
    # Open and read the local HTML file
    # 'r' means read mode, encoding='utf-8' handles special characters
    with open(html_file_name, 'r', encoding='utf-8') as file:
        html_content = file.read()

    # Create a BeautifulSoup object to parse the HTML
    # 'html.parser' is the built-in Python parser
    soup = BeautifulSoup(html_content, 'html.parser')

    # --- Now you can extract data ---

    # 1. Get the title of the page
    page_title = soup.find('title').text
    print(f"Page Title: {page_title}")

    # 2. Get the main heading (h1)
    main_heading = soup.find('h1').text
    print(f"Main Heading: {main_heading}")

    # 3. Find all paragraphs (<p> tags)
    all_paragraphs = soup.find_all('p')
    print(f"\nFound {len(all_paragraphs)} paragraphs:")
    
    # Loop through each paragraph and print its text
    for i, p in enumerate(all_paragraphs):
        print(f"  Paragraph {i+1}: {p.text}")

    # 4. Find a specific item (e.g., the paragraph inside the 'content' div)
    content_div_paragraph = soup.find('div', class_='content').find('p').text
    print(f"\nParagraph in content div: {content_div_paragraph}")

    # 5. Find the link (<a> tag) and get its 'href' attribute
    link = soup.find('a')
    if link:
        print(f"\nFound a link to: {link['href']}")


except FileNotFoundError:
    print(f"Error: The file '{html_file_name}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")