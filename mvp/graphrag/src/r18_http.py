"""R18: exercise the archived HTTP boundary via an explicit secure executor."""
import http.client
import json
import threading
from contextlib import contextmanager
from demo_secure_http import build_server

@contextmanager
def endpoint(registry, executor):
    server = build_server(registry, executor)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        def request(token, question=None, body=None):
            host = f"127.0.0.1:{server.server_port}"
            headers = {"Content-Type": "application/json", "Origin":"http://"+host}
            if token:
                headers["Authorization"]="Bearer "+token
            conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=400)
            try:
                conn.request("POST","/api/ask",json.dumps(body if body is not None else {"question":question}),headers)
                r=conn.getresponse()
                return r.status,json.loads(r.read())
            finally:
                conn.close()
        yield request
    finally:
        server.shutdown()
        worker.join(timeout=10)
        server.server_close()
