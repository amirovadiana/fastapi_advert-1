import requests


response = requests.post('http://localhost:8000/advertisement/',
                        json={
                            'title': 'Computer chair',
                            'description': 'Gaming computer chair',
                            'price': '12352.50',
                            'author': 'Seleznev Egor'
                        })

response = requests.post('http://localhost:8000/advertisement/',
                        json={
                            'title': 'Desk lamp',
                            'description': 'A clamp-on desk lamp for working and reading. USB powered',
                            'price': '2152.00',
                            'author': 'Petrova Marina'
                        })

response = requests.post('http://localhost:8000/advertisement/',
                        json={
                            'title': 'Buy records',
                            'description': 'I will buy vinyl music records in good condition',
                            'price': '4999.90',
                            'author': 'Malinin Grigoriy'
                        })

# response = requests.post('http://localhost:8000/advertisement/',
#                         json={
#                             'title': 'headphones',
#                             'description': 'Wireless Bluetooth headphones for sale',
#                             'price': '14299.90',
#                             'author': 'Kruglova Irina'
#                         })

# response = requests.post('http://localhost:8000/advertisement/',
#                         json={
#                             'title': 'Buy records',
#                             'description': 'I will buy vinyl music records in good condition',
#                             'author': 'Malinin Grigoriy'
#                         })

# response = requests.post('http://localhost:8000/advertisement/',
#                         json={
#                             'title': 'Buy records',
#                             'description': 'I will buy vinyl music records in good condition',
#                             'price': '-5',
#                             'author': 'Malinin Grigoriy'
#                         })

# response = requests.post('http://localhost:8000/advertisement/',
#                         json={
#                             'title': 'Exchange interesting books. We prioritize the following genres: detective stories, classic literature. Editions published no later than 2000 will be considered',
#                             'description': 'Book exchange',
#                             'price': '0.00',
#                             'author': 'Steclova Karina'
#                         })

# response = requests.get('http://localhost:8000/advertisement/1')

# response = requests.patch('http://localhost:8000/advertisement/1',
#                         json={
#                             'price': '12550.50',
#                         })

# response = requests.get('http://localhost:8000/advertisement/',
#                         params={
#                             'author': 'Malinin Grigoriy'
#                         })

# response = requests.post('http://localhost:8000/advertisement',
#                         json={
#                             'title': 'Selling an antique bookcase',
#                             'description': 'a great antique cabinet in a stained glass style',
#                             'price': '350000.00',
#                             'author': 'Malinin Grigoriy'
#                         })

# response = requests.get('http://localhost:8000/advertisement/',
#                         params={
#                             'title': 'Buy records',
#                             'author': 'Malinin Grigoriy'
#                         })

# response = requests.delete('http://localhost:8000/advertisement/4')

# response = requests.get('http://localhost:8000/advertisement/4')

# response = requests.get('http://localhost:8000/advertisement/1')

print(response.text)
print(response.status_code)