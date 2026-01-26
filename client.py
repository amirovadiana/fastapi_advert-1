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

response = requests.post('http://localhost:8000/advertisement/',
                        json={
                            'title': 'Headphones',
                            'description': 'Wireless Bluetooth headphones for sale',
                            'price': '14299.90',
                            'author': 'Kruglova Irina'
                        })

response = requests.post('http://localhost:8000/advertisement',
                        json={
                            'title': 'Selling an antique bookcase',
                            'description': 'A great antique cabinet in a stained glass style',
                            'price': '350000.00',
                            'author': 'Malinin Grigoriy'
                        })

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

# response = requests.post('http://localhost:8000/advertisement/',
#                         json={
#                             'title': 'Computer table',
#                             'description': 'Comfortable computer table',
#                             'price': '14500.75',
#                             'author': 'Seleznev Egor'
#                         })

# response = requests.delete('http://localhost:8000/advertisement/6')

# response = requests.get('http://localhost:8000/advertisement/6')

# response = requests.patch('http://localhost:8000/advertisement/1',
#                         json={
#                             'description': 'Chair',
#                             'price': '11352.50',
#                         })

# response = requests.patch('http://localhost:8000/advertisement/1',
#                         json={
#                             'title': 'Sofa',
#                             'description': 'Soft comfortable sofa',
#                             'price': '42359.00',
#                             'author': 'Saharova Elena'
#                         })

# response = requests.patch('http://localhost:8000/advertisement/1',
#                         json={
#                             'title': 'Exchange interesting books. We prioritize the following genres: detective stories, classic literature. Editions published no later than 2000 will be considered',
#                             'description': '',
#                             'price': '-20.50',
#                             'author': 'The last name and first name of the author of the advertisement are indicated here'
#                         })

# response = requests.get('http://localhost:8000/advertisement/?author=Malinin')


# response = requests.get('http://localhost:8000/advertisement/',
#                         params={
#                             'title': 'Selling',
#                             'description': 'antique cabinet',
#                             'price': '350000.00',
#                             'author': 'Malinin'
#                         })

# response = requests.get('http://localhost:8000/advertisement/',
#                         params={
                            # 'title': 'Exchange interesting books. We prioritize the following genres: detective stories, classic literature. Editions published no later than 2000 will be considered',
                            # 'description': '',
                            # 'price': '-20.50',
                            # 'author': 'The last name and first name of the author of the advertisement are indicated here'
                        # })

# response = requests.get('http://localhost:8000/advertisement/1')

print(response.text)
print(response.status_code)
