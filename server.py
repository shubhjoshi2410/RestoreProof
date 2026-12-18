"""Optional loopback bridge for a trusted OpenAI-compatible chat endpoint."""
import json, os, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST='127.0.0.1:8787'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None

class Handler(BaseHTTPRequestHandler):
    def send(self,status,body,mime='application/json'):
        self.send_response(status)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.headers.get('Host')!=HOST or self.path!='/':return self.send_error(404)
        self.send(200,Path(__file__).with_name('index.html').read_bytes(),'text/html')
    def do_POST(self):
        if (self.path!='/review' or self.headers.get('Host')!=HOST or
            self.headers.get('Origin')!='http://'+HOST or
            self.headers.get_content_type()!='application/json'):return self.send_error(403)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=4096:return self.send_error(400)
            brief=json.loads(self.rfile.read(n))['brief']
            if not isinstance(brief,str):return self.send_error(400)
            url=os.environ['CHAT_URL']
            if not url.startswith('https://'):raise ValueError()
            body=json.dumps(dict(model=os.environ['CHAT_MODEL'],messages=[dict(role='user',content=brief)])).encode()
            req=urllib.request.Request(url,body,{'Authorization':'Bearer '+os.environ['CHAT_KEY'],'Content-Type':'application/json'})
            with urllib.request.build_opener(NoRedirect()).open(req,timeout=25) as response:
                content=json.loads(response.read(1000000))['choices'][0]['message']['content']
            if not isinstance(content,str):raise ValueError()
        except Exception:
            return self.send(502,b'{"error":"Check CHAT_URL, CHAT_KEY, CHAT_MODEL and provider compatibility. Manual brief remains available."}')
        self.send(200,json.dumps({'review':'AI suggestion. Verify independently.\n'+content}).encode())
if __name__=='__main__':
    print('Open http://'+HOST+'/',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8787),Handler).serve_forever()
