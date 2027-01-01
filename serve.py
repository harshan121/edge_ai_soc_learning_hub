from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os, webbrowser
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site'))
for port in range(8088,8100):
    try:
        server=ThreadingHTTPServer(('127.0.0.1',port),SimpleHTTPRequestHandler)
        break
    except OSError:
        continue
else:
    raise SystemExit('Ports 8088 through 8099 unavailable')
url='http://127.0.0.1:%d/'%port
print(url,'  Ctrl+C stops the lab',flush=True)
webbrowser.open(url)
try:
    server.serve_forever()
except KeyboardInterrupt:
    server.server_close()
