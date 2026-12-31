import requests
from bs4 import BeautifulSoup
import csv

# Function to scrape product details
def scrape_product(url):
    # Send a GET request to the URL
    response = requests.get(url)

    # Parse the HTML content
    soup = BeautifulSoup(response.content, 'html.parser')

    # Extract product title
    try:
        product_title = soup.find('h1', itemprop='name').text.strip()
    except AttributeError:
        product_title = "not found"

    # Extract product price
    try:
        product_price = soup.find('span', itemprop='price').text.strip()
    except AttributeError:
        product_price = "not found"

    # Extract product description HTML
    try:
        description_div = soup.find('div', id='description', class_='tab-pane fade in active').find('div', class_='product-description')
        product_description_html = str(description_div)
    except AttributeError:
        product_description_html = "not found"

    # Extract product SKU
    try:
        product_sku = soup.find('span', itemprop='sku').text.strip()
    except AttributeError:
        product_sku = "not found"

    return product_title, product_price, product_description_html, product_sku

# CSV file paths
input_file = 'bs-astrollcages-urls.csv'  # Update this path with the actual path to your input CSV
output_file = 'bs-astrollcages-product-details.csv'

# Reading and writing to CSV
with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    # Skip the header row in the input file
    next(reader)

    # Write the headers to the output file
    headers = ['Product Title', 'Product Price', 'Product Description HTML', 'Product SKU']
    writer.writerow(headers)

    # Iterate through the URLs and scrape the product details
    for row in reader:
        url = row[0]
        product_details = scrape_product(url)
        writer.writerow(product_details)
        print(f'Product details saved for URL: {url}')

print('All product details saved to CSV file.')
