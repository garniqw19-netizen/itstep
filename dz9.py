
import requests

for page in range(1, 51):

    if page == 1:
        response = requests.get('http://books.toscrape.com')
    else:
        response = requests.get(f'http://books.toscrape.com/catalogue/page-{page}.html')

    response_text = response.text
    response_parse = response_text.split('<h3>')

    for parse_elem_1 in response_parse:
        if 'title="' in parse_elem_1:
            book_title = parse_elem_1.split('title="')[1].split('"')[0]
            print(book_title)
