from contextlib import chdir
import os
from pathlib import Path
import unittest
from unittest.mock import patch


class HealthCheckTest(unittest.TestCase):
    def test_get_root(self):
        from gunicorn.util import import_app

        with patch.dict(os.environ, {"GCP_PROJECT": "dummy"}, clear=True):
            with chdir(Path(__file__).parent / "src"):
                app = import_app('functions_framework:create_app("http_handler")')
                response = app.test_client().get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")
