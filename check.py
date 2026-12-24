from pathlib import Path
import re, json, xml.etree.ElementTree as xml
from html.parser import HTMLParser
p=Path('public')
class Audit(HTMLParser):
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        for key in ['href','src']:
            x=attrs.get(key,'')
            if x.startswith('/'):
                target=p/x[1:].split('?')[0]
                if x.endswith('/'):target=target/'index.html'
                assert target.is_file(),(f,target)
            if x.startswith('#'):assert 'id="'+x[1:]+'"' in s
        if tag=='img': assert 'alt' in attrs
titles=set()
for f in sorted(p.glob('**/*.html')):
    s=f.read_text()
    Audit().feed(s)
    assert s.count('<h1>')==1
    title=re.search('<title>(.*?)</title>',s)[1]
    assert title not in titles
    titles.add(title)
    json.loads(re.search('<script type="application/ld\\+json">(.*?)</script>',s)[1])
assert len(titles)==len(xml.parse(p/'sitemap.xml').getroot())+1
print(len(titles),'documents passed link, image, heading, title and structured data checks')
