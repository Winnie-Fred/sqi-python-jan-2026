import requests

from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url).text

soup = BeautifulSoup(response, 'html.parser')

# h1 = soup.find("h1")

# divs = soup.find_all("div")

# print(divs)

# page_header_div = soup.find("div", class_="page-header")

# # print(page_header_div)

# h1_in_page_header_div = page_header_div.find("h1")

# print(h1_in_page_header_div)


# h1_in_page_header_div = soup.select("div.page-header h1")

# print(h1_in_page_header_div)

# Count total number of books
article_pods = soup.select("div li article.product_pod")
total_no_of_books = len(article_pods)
print(f"There are {total_no_of_books} books")

# Calculate the average price

prices_p = soup.select("div li div.product_price p.price_color")

prices = [float(price_p.text[2:]) for price_p in prices_p]

print(f"Average price is: {round(sum(prices)/total_no_of_books, 2)}")


# Find the most expensive book

titles_a = soup.select("div li article.product_pod h3 a")

titles_texts = [title_a.text for title_a in titles_a]

titles_with_prices = list(zip(titles_texts, prices))


def get_second_elem(tuple):
    return tuple[1]

most_expensive, highest_price = max(titles_with_prices, key=get_second_elem)

print(f"The most expensive book is {most_expensive} and it costs {highest_price}")
