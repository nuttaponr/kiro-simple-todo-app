import pytest

class TestHealthEndpoint:
    def test_health_check(self, client):
        response = client.get('/health')
        assert response.status_code == 200
        assert response.json == {'status': 'ok'}

class TestViewTasks:
    def test_index_page_loads(self, client):
        response = client.get('/')
        assert response.status_code == 200
        assert b'<!DOCTYPE html>' in response.data

    def test_empty_task_list(self, client):
        response = client.get('/')
        assert response.status_code == 200

class TestAddTask:
    @pytest.mark.parametrize("task_title", [
        "Buy groceries",
        "Complete project",
        "Call dentist",
        "Read book"
    ])
    def test_add_valid_task(self, client, task_title):
        response = client.post('/add', data={'title': task_title}, follow_redirects=True)
        assert response.status_code == 200
        assert task_title.encode() in response.data

    def test_add_empty_task(self, client):
        response = client.post('/add', data={'title': ''}, follow_redirects=True)
        assert response.status_code == 200

    def test_add_whitespace_task(self, client):
        response = client.post('/add', data={'title': '   '}, follow_redirects=True)
        assert response.status_code == 200

    def test_add_multiple_tasks(self, client):
        client.post('/add', data={'title': 'Task 1'})
        client.post('/add', data={'title': 'Task 2'})
        response = client.get('/')
        assert b'Task 1' in response.data
        assert b'Task 2' in response.data

class TestCompleteTask:
    def test_complete_existing_task(self, client):
        client.post('/add', data={'title': 'Test task'})
        response = client.post('/complete/1', follow_redirects=True)
        assert response.status_code == 200

    def test_complete_nonexistent_task(self, client):
        response = client.post('/complete/999', follow_redirects=True)
        assert response.status_code == 200

    @pytest.mark.parametrize("task_id", [1, 2, 3])
    def test_complete_multiple_tasks(self, client, task_id):
        for i in range(1, 4):
            client.post('/add', data={'title': f'Task {i}'})
        response = client.post(f'/complete/{task_id}', follow_redirects=True)
        assert response.status_code == 200

class TestDeleteTask:
    def test_delete_existing_task(self, client):
        client.post('/add', data={'title': 'Task to delete'})
        response = client.post('/delete/1', follow_redirects=True)
        assert response.status_code == 200
        assert b'Task to delete' not in response.data

    def test_delete_nonexistent_task(self, client):
        response = client.post('/delete/999', follow_redirects=True)
        assert response.status_code == 200

    def test_delete_all_tasks(self, client):
        client.post('/add', data={'title': 'Task 1'})
        client.post('/add', data={'title': 'Task 2'})
        client.post('/delete/1')
        response = client.post('/delete/2', follow_redirects=True)
        assert response.status_code == 200
