"""Offline preflight for the author sample template and First Page exports."""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class Sample(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = {k: [] for k in ('title','h1','header','article','footer','a')}
        self.stack = []
        self.links = []
        self.problems = []
        self.mobile = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag in self.parts:
            self.stack.append(tag)
        if tag == 'a':
            self.links.append(attr.get('href') or '')
        if tag == 'meta' and attr.get('name') == 'viewport':
            self.mobile = 'width=device-width' in (attr.get('content') or '')
        if tag in ('form','script','iframe','link','img','base','object') or any(k.startswith('on') for k in attr):
            self.problems.append(f'Unexpected element or event handler on <{tag}>.')

    def handle_data(self, data):
        for tag in self.stack:
            self.parts[tag].append(data)

    def handle_endtag(self, tag):
        if tag in self.stack:
            self.stack.remove(tag)


def preflight(html):
    p = Sample()
    p.feed(html)
    p.close()
    issues = p.problems
    text = {k:' '.join(' '.join(v).split()) for k,v in p.parts.items()}
    for tag, value in text.items():
        if not value:
            issues.append(f'Add text inside <{tag}>.')
    if text['h1'] not in text['title']:
        issues.append('Match the browser title to your book heading.')
    for original in ('Sea Room', 'Nell Ash', 'Every room in the hotel', 'Sunday letter',
                     'The Ferry at Dusk', 'Rowan Vale', 'On the evening the river froze', 'instalment in your inbox'):
        if any(original in v for v in text.values()):
            issues.append(f'Replace sample text containing “{original}”.')
    if not p.mobile:
        issues.append('Restore the mobile viewport meta tag.')
    if len(p.links) != 1:
        issues.append('Keep exactly one newsletter link.')
    else:
        try:
            url = urlsplit(p.links[0])
            host = (url.hostname or '').rstrip('.')
            valid = (url.scheme == 'https' and '.' in host and url.username is None
                     and not any(c.isspace() or c == chr(92) for c in p.links[0])
                     and not any(host == d or host.endswith('.'+d) for d in ('example.org','example.com','example.net')))
            _ = url.port
        except ValueError:
            valid = False
        if not valid:
            issues.append('Replace the link with your public HTTPS signup URL.')
    return issues


if __name__ == '__main__':
    try:
        problems = preflight(Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').read_text(encoding='utf-8'))
    except (OSError, UnicodeError) as error:
        sys.exit(str(error))
    if problems:
        print(*problems, sep='\n')
        sys.exit(1)
    print('Basic checks passed. Open the page on a phone and test the public signup link yourself.')
