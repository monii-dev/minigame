"""Local static server. Usage: python serve.py [port]."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
import sys
ROOT = Path(__file__).resolve().parent
if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv)>1 else 8000
    print(f'ARCADE: http://localhost:{port}', flush=True)
    ThreadingHTTPServer(('127.0.0.1',port), partial(SimpleHTTPRequestHandler, directory=str(ROOT))).serve_forever()
