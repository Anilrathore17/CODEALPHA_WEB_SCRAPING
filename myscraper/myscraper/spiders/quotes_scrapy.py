import scrapy

# Define a new Spider class
class QuotesSpider(scrapy.Spider):
    
    # name: A unique name for this spider
    name = "quotes"

    # start_urls: A list of URLs where the spider will begin to crawl
    start_urls = [
        'http://quotes.toscrape.com/page/1/',
        'http://quotes.toscrape.com/page/2/',
    ]

    # parse: This is the main method that Scrapy calls to handle
    # the downloaded response for each of the start_urls.
    def parse(self, response):
        
        # We loop through each 'div' with the class 'quote' on the page
        for quote in response.css('div.quote'):
            
            # Use CSS selectors to find the text and author
            text = quote.css('span.text::text').get()
            author = quote.css('small.author::text').get()
            
            # 'yield' returns the extracted data as a dictionary
            # Scrapy handles collecting this data for you.
            yield {
                'text': text,
                'author': author,
            }