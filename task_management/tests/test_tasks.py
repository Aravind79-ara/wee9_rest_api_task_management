def test_tasks_requires_auth1(client):
  res=client.get('/api/tasks')
  assert res.status_code==401
  
  