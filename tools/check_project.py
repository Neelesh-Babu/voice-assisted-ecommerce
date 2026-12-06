"""Offline source checks; not a browser, backend, GUI or contract test."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, shutil, subprocess, sys
ROOT = Path(__file__).resolve().parents[1]
MODE = 'web'
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ('src', 'href') and value:
                self.links.append(value)

def check():
    if MODE == 'web':
        pages = sorted(ROOT.glob('*.html'))
        assert (ROOT / 'index.html').is_file(), 'Missing entry page'
        missing = set()
        for page in pages:
            parser = Links(); parser.feed(page.read_text(encoding='utf-8-sig', errors='replace')); parser.close()
            for link in parser.links:
                u = urlsplit(link)
                if u.scheme or u.netloc or not u.path or u.path.startswith('/'):
                    continue
                if not (page.parent / unquote(u.path)).exists():
                    missing.add((page.name, u.path))
        print(f'Parsed {len(pages)} top-level HTML pages; {len(missing)} unresolved relative references (review warnings).')
        for page, link in sorted(missing):
            print(f'WARNING {page}: {link}')
        js = [p for p in (ROOT/'script.js',ROOT/'script2.js',ROOT/'anycontrol.js',ROOT/'js/app.js',ROOT/'js/main.js',ROOT/'js/contact.js') if p.is_file()]
        if shutil.which('node'):
            for path in js: subprocess.run(['node','--check',str(path)],check=True)
            print(f'JavaScript syntax checked: {len(js)} selected files')
        else:
            print('SKIP JavaScript syntax: Node.js unavailable')
    elif MODE == 'desktop':
        compile((ROOT/'main.py').read_text(encoding='utf-8'), 'main.py', 'exec')
        for asset in ('1.png','2.png','Prey-logo-1-icon.ico'):
            assert (ROOT/asset).stat().st_size > 0, asset
        print('Python syntax and three required asset files checked; GUI not launched.')
    elif MODE == 'nft':
        for path in ROOT.rglob('*.json'):
            if '.git' not in path.parts and 'node_modules' not in path.parts:
                json.loads(path.read_text(encoding='utf-8-sig'))
        for file in ('src/App.js','contracts/NFT.sol','test/NFT.js','package-lock.json','hardhat.config.js'):
            assert (ROOT/file).is_file(), file
        for line in (ROOT/'.env.example').read_text().splitlines():
            if '=' in line and not line.startswith('#'):
                assert not line.split('=',1)[1].strip().strip('\"\''), 'Nonempty sample credential'
        print('JSON, required sources and empty sample credentials checked; no npm install, compile or deployment.')
    print('Offline check completed.')
if __name__ == '__main__':
    check()
