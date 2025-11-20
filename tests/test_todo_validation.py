import pytest

class TestInputValidation:
    @pytest.mark.parametrize("special_input", [
        "<script>alert('xss')</script>",
        "Task with 'quotes'",
        'Task with "double quotes"',
        "Task with\nnewline",
        "Task with\ttab",
        "Very " * 100 + "long task"
    ])
    def test_special_characters(self, client, special_input):
        response = client.post('/add', data={'title': special_input}, follow_redirects=True)
        assert response.status_code == 200

    def test_missing_title_field(self, client):
        response = client.post('/add', data={}, follow_redirects=True)
        assert response.status_code == 200

    def test_unicode_characters(self, client):
        response = client.post('/add', data={'title': '测试任务 🎉'}, follow_redirects=True)
        assert response.status_code == 200

class TestTaskOperations:
    def test_complete_then_delete(self, client):
        client.post('/add', data={'title': 'Task'})
        client.post('/complete/1')
        response = client.post('/delete/1', follow_redirects=True)
        assert response.status_code == 200

    def test_task_id_persistence(self, client):
        client.post('/add', data={'title': 'Task 1'})
        client.post('/add', data={'title': 'Task 2'})
        client.post('/delete/1')
        response = client.post('/add', data={'title': 'Task 3'}, follow_redirects=True)
        assert response.status_code == 200

class TestInvalidRequests:
    def test_get_add_endpoint(self, client):
        response = client.get('/add')
        assert response.status_code == 405

    def test_get_complete_endpoint(self, client):
        response = client.get('/complete/1')
        assert response.status_code == 405

    def test_get_delete_endpoint(self, client):
        response = client.get('/delete/1')
        assert response.status_code == 405

    def test_invalid_task_id_format(self, client):
        response = client.post('/complete/abc', follow_redirects=True)
        assert response.status_code == 404
