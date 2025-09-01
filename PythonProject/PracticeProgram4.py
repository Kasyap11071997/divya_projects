import requests

head = {"content-type" : "application/json" }

payload = { "username" : "Divya",
"old_password" :"Kasyap@123",
"new_password" : "Kasyap@123"
}

#response = requests.post("http://127.0.0.1:5000/add_user", headers= head, json=payload)
#print(response.json())
#assert response.status_code == 201
get_url = "http://127.0.0.1:5000"
response_get = requests.get(get_url + '/users',headers= head)
print(response_get.json())
assert response_get.status_code == 200

response_put = requests.put("http://127.0.0.1:5000/update_user",headers=head,json = payload)
print(response_put.json(),response_put.status_code)
assert response_put.status_code == 400
assert response_put.json()['message'] == 'New password cannot be the same as old password'


