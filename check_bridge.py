import sys,os,threading,io,json
from unittest.mock import patch
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import server
from playwright.sync_api import sync_playwright
for name in ("CHAT_KEY","CHAT_URL","CHAT_MODEL"): os.environ.pop(name,None)
http=server.ThreadingHTTPServer(('127.0.0.1',8787),server.Handler)
threading.Thread(target=http.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 page=b.new_page()
 page.goto('http://127.0.0.1:8787/')
 page.click('#importer')
 page.set_input_files('#file','jobs.csv')
 page.wait_for_selector('dialog',state='hidden')
 page.click('#review summary')
 page.click('#ask')
 page.wait_for_selector('#answer:has-text("Check CHAT_URL")')
 with patch.dict(os.environ,CHAT_URL='https://example.invalid',CHAT_KEY='fake',CHAT_MODEL='fixture'),patch('urllib.request.build_opener') as build:
  build.return_value.open.return_value=io.BytesIO(b'{"choices":[{"message":{"content":"Mock response"}}]}')
  page.click('#ask')
  page.wait_for_selector('#answer:has-text("Mock response")')
  data=build.return_value.open.call_args.args[0].data
  assert b'Payroll replica' not in data and b'1 passed' in data
  print('mock and missing configuration passed')
http.shutdown()
