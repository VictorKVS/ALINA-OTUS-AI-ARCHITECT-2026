"""CMP01 / ALG-EXP-19-003; ADR-EXP-19-001 (PROPOSED).
Loopback HTTP integration, R18 trust boundary retained.
No raw model tokens; no additional LLM calls.
Limitations: single-threaded server, check/write race, fixed early status on separate endpoint.
Qualification: NOT_PERFORMED.
"""
import json
from demo_secure_http import build_server
from r18_core import answer
from r19_security_gate import build_gate
from r19_stream import prepare, transmit, frame

def build_stream_server(registry, store, model, port=0):
    def execute(question, principal):
        return answer(store, question, principal, model)
    server = build_server(registry, execute, port)
    Base = server.RequestHandlerClass

    class Handler(Base):
        def do_POST(self):
            if self.path not in {"/api/ask/stream", "/api/ask/progress"}:
                return super().do_POST()
            host = f"127.0.0.1:{self.server.server_port}"
            if self.headers.get("Host") != host or self.headers.get("Origin") != "http://" + host:
                return self.reply(403, {"status": "DENIED"})
            header = self.headers.get("Authorization")
            principal = registry.authenticate(header)
            if principal is None:
                return self.reply(401, {"status": "UNAUTHORIZED"})
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 16384:
                    return self.reply(413, {"status": "INVALID_SIZE"})
                if self.headers.get("Transfer-Encoding"):
                    raise ValueError("Invalid framing")
                self.connection.settimeout(10)
                body = json.loads(self.rfile.read(size))
                if not isinstance(body, dict) or set(body) != {"question"}:
                    raise ValueError("Invalid contract")
                question = body["question"]
                if not isinstance(question, str) or not 1 <= len(question.strip()) <= 2000:
                    raise ValueError("Invalid question")
            except (ValueError, TypeError, OSError):
                return self.reply(400, {"status": "INVALID_REQUEST"})
            if self.path == "/api/ask/progress":
                return self.progress(question.strip(), header, principal)
            try:
                trace = []
                result = answer(store, question.strip(), principal, model, trace=trace)
                frames = prepare(result)
                gate = build_gate(registry, store, header, principal, trace, result)
            except PermissionError:
                return self.reply(403, {"status": "DENIED"})
            except Exception:
                return self.reply(503, {"status": "UNAVAILABLE"})
            self.close_connection = True
            try:
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("Connection", "close")
                self.end_headers()
                def write(data):
                    self.wfile.write(data)
                    self.wfile.flush()
                transmit(frames, gate, write)
            except OSError:
                return
        def progress(self, question, header, principal):
            # Fixed acknowledgement only; no model, query or retrieval metadata.
            self.close_connection = True
            try:
                if registry.authenticate(header) != principal:
                    return self.reply(403, {"status": "DENIED"})
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("Connection", "close")
                self.end_headers()
                def write(data):
                    self.wfile.write(data)
                    self.wfile.flush()
                write(b'event: progress\ndata: {"status":"PROCESSING"}\n\n')
                try:
                    trace = []
                    result = answer(store, question, principal, model, trace=trace)
                    frames = prepare(result)
                    gate = build_gate(registry, store, header, principal, trace, result)
                except Exception:
                    write(frame("error", {"status": "UNAVAILABLE"}))
                    return
                transmit(frames, gate, write)
            except OSError:
                return
    server.RequestHandlerClass = Handler
    return server
