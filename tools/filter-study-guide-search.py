"""Exclude practice feedback from Quarto search entries for the guides with reviewed practice panels."""
import json
import re
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class FeedbackText(HTMLParser):
    def __init__(self, feedback_class):
        super().__init__()
        self.feedback_class = feedback_class
        self.panels = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == 'details' and self.feedback_class in (dict(attrs).get('class') or '').split():
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == 'details' and self.current is not None:
            self.panels.append(' '.join(''.join(self.current).split()))
            self.current = None


def filter_guide(output, entries, week, expected_panels):
    route = f'weeks/week{week:02d}.html'
    parser = FeedbackText(f'week{week:02d}-feedback')
    parser.feed((output / route).read_text())
    if len(parser.panels) != expected_panels or not all(parser.panels):
        raise SystemExit(f'Expected {expected_panels} rendered Week {week} feedback panels')
    guide_entries = [entry for entry in entries if urlsplit(entry['href']).path == route]
    if not guide_entries:
        raise SystemExit(f'Week {week} is missing from the course search index')

    panels = [re.compile(r'\s+'.join(map(re.escape, panel.split()))) for panel in parser.panels]
    for entry in guide_entries:
        original = unescape(entry['text'])
        content = original
        for panel in panels:
            content = panel.sub('', content)
        if content != original:
            entry['text'] = escape(content, quote=False)


def main():
    output = Path('docs')
    index = output / 'search.json'
    entries = json.loads(index.read_text())
    for week, expected_panels in ((1, 16), (2, 16), (3, 16), (4, 16), (5, 16), (6, 16), (7, 16), (8, 16), (9, 16), (11, 16), (12, 16), (13, 16), (14, 16)):
        filter_guide(output, entries, week, expected_panels)
    index.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
