import requests


payload = {
    'tilte': 'My Task',
    'body' : 'text',
    'UserId' : '1'
}

respons = requests.post(
    'https://jsonplaceholder.typicode.com/posts', 
    json=payload,
    timeout=5
)


print('код ', respons.status_code)

print(respons.json())