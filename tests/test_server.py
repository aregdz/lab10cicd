import os
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import urlopen
from urllib.error import HTTPError

from app.server import Handler


class TestApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["APP_ENV"] = "test"
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_health(self):
        with urlopen(self.url + "/health") as result:
            self.assertEqual(result.status, 200)
            self.assertIn(b'"status": "ok"', result.read())

    def test_index(self):
        with urlopen(self.url + "/") as result:
            self.assertEqual(result.status, 200)
            self.assertIn(b"Lab 10", result.read())

    def test_unknown_page(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.url + "/not-found")
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
