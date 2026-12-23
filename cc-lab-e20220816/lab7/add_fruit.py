
import json
import requests

url = 'https://wsporgbph9.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

# POST: Add Grapes
final_url = f'{url}/fruit'

print("POST Payload:")
print(json.dumps(new_fruit, indent=4))

response = requests.post(final_url, json=new_fruit)

print("\nPOST Response:")
print(json.dumps(response.json(), indent=4))

# GET: Retrieve Grapes
final_url = f'{url}/fruit/Grapes'

response = requests.get(final_url, params={'color': 'Green'})

print("\nGET Response:")
print(json.dumps(response.json(), indent=4))
