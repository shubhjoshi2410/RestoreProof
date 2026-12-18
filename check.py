from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
    page=b.new_page()
    page.goto((root/'index.html').as_uri())
    for i,v in enumerate(['2h 30m','6h 50m','3h 50m','Unknown']):
        page.locator('nav button').nth(i).click()
        assert page.inner_text('#total')==v
    page.locator('nav button').nth(2).click()
    for rate,expected in [('115','Over target'),('116','Within target'),('0','Check inputs')]:
        page.fill('#rate',rate)
        assert page.text_content('#status')==expected
    page.fill('#rate','125')
    page.select_option('#proof',index=2)
    assert 'failed' in page.inner_text('#verdict')
    for f,v in [('summary.html','4 / 5'),('jobs.csv','1 / 4')]:
        page.click('#importer')
        page.set_input_files('#file',root/f)
        page.wait_for_selector('dialog',state='hidden')
        assert page.inner_text('#jobs')==v
        assert page.inner_text('#total')=='3h 50m'
    page.click('#importer')
    page.set_input_files('#file',dict(name='bad.csv',mimeType='text/csv',buffer=b'Name\nNothing'))
    page.wait_for_selector('#error:not(:empty)')
    assert page.inner_text('#jobs')=='1 / 4'
    page.click('dialog button')
    page.set_viewport_size({'width':375,'height':810})
    assert page.evaluate('document.body.scrollWidth<=375')
    print('14 browser checks passed')
    page.locator('nav button').nth(2).click()
    assert '20 min late' in page.inner_text('#compare')
    page.click('#apply')
    assert page.inner_text('#total')=='4h 20m'
    page.click('#benchmark summary')
    import json
    fixture=[dict(id=i+1,minutes=m,status='BLOCKED' if m is None else 'MET' if m<=240 else 'LATE') for i,m in enumerate([150,410,241,240,None,260])]
    for data,score in [(fixture,'6/6'),(fixture[:-1],'Paste a JSON'),(fixture[:-1]+[dict(id=6,minutes=240,status='MET')],'5/6')]:
        page.fill('#reply',json.dumps(data))
        page.click('#verify')
        assert page.inner_text('#score').startswith(score)
    print('5 stress and scoring checks passed')
