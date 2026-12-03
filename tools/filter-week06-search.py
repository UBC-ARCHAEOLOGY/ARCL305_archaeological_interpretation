"""Exclude practice feedback from the Week 6 Quarto search entries."""
import json
import re
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class FeedbackText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.panels = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == 'details' and 'week06-feedback' in (dict(attrs).get('class') or '').split():
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == 'details' and self.current is not None:
            self.panels.append(' '.join(''.join(self.current).split()))
            self.current = None


route = 'weeks/week06.html'
output = Path('docs')
parser = FeedbackText()
parser.feed((output / route).read_text())
if len(parser.panels) != 16 or not all(parser.panels):
    raise SystemExit('Expected sixteen rendered Week 6 feedback panels')
index = output / 'search.json'
entries = json.loads(index.read_text())
week_entries = [entry for entry in entries if urlsplit(entry['href']).path == route]
if not week_entries:
    raise SystemExit('Week 6 is missing from the course search index')

for entry in week_entries:
    original = entry['text']
    content = unescape(original)
    for panel in parser.panels:
        content = re.sub(r'\s+'.join(map(re.escape, panel.split())), '', content)
    if content != unescape(original):
        entry['text'] = escape(content, quote=False)
index.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n')
