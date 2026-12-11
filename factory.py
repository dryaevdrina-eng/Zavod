import os, sys, threading, functools, http.server, socketserver

def res(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)

DATA = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "ZavodIdle")
os.makedirs(DATA, exist_ok=True)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

def start_server():
    # Fixed port keeps the same address on every launch,
    # so the game's saved progress is always found.
    handler = functools.partial(Quiet, directory=res("."))
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    for port in range(47321, 47341):
        try:
            srv = socketserver.ThreadingTCPServer(("127.0.0.1", port), handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            return port
        except OSError:
            continue
    raise SystemExit("No free port")

def main():
    url = "http://127.0.0.1:%d/factory-idle.html" % start_server()
    try:
        import webview
    except ImportError:
        import webbrowser, time
        webbrowser.open(url)
        print("Game is running at", url, "- close this window to exit.")
        while True:
            time.sleep(3600)
    webview.create_window("Zavod", url, width=480, height=860, min_size=(380, 600))
    webview.start(private_mode=False, storage_path=DATA)

if __name__ == "__main__":
    main()
