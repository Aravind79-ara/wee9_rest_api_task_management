def test_register(client):
   res = client.post('/api/auth/         register', json={
    'username': 'test',
    'email': 'test@test.com',
    'password': '123456'
      })
   assert res.status_code == 201
