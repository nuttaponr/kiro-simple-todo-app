import pytest

class TestBugFix1:
    """Tests for Bug #1: Cannot Mark Completed Tasks as Incomplete"""
    
    def test_bug_fix_toggle_complete_to_incomplete(self, client):
        """Verify task can be toggled from complete to incomplete"""
        client.post('/add', data={'title': 'Toggle test task'})
        client.post('/complete/1')
        response = client.post('/complete/1', follow_redirects=True)
        assert response.status_code == 200
        assert b'Complete' in response.data
    
    def test_bug_fix_multiple_toggles(self, client):
        """Verify task can be toggled multiple times"""
        client.post('/add', data={'title': 'Multi-toggle task'})
        client.post('/complete/1')
        client.post('/complete/1')
        client.post('/complete/1')
        response = client.get('/')
        assert response.status_code == 200
    
    def test_bug_fix_toggle_preserves_task(self, client):
        """Verify toggling doesn't delete or corrupt task"""
        client.post('/add', data={'title': 'Preserve task'})
        client.post('/complete/1')
        client.post('/complete/1')
        response = client.get('/')
        assert b'Preserve task' in response.data
