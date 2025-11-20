import pytest
import sys
import os
from threading import Thread
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/todo-app'))

@pytest.fixture(scope='session')
def app():
    from app import app as flask_app
    flask_app.config['TESTING'] = True
    return flask_app

@pytest.fixture(scope='session')
def client(app):
    return app.test_client()

@pytest.fixture(autouse=True)
def reset_tasks():
    from app import tasks
    tasks.clear()
    import app as app_module
    app_module.task_id = 0
    yield
    tasks.clear()
    app_module.task_id = 0
