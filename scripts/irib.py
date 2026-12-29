"""Fetch kgkaku/IRIB-Live-Channels-Playlist epg.xml (MIT, from Telewebion) and add it as an extra source.
Channel ids become <id>.irib; the playlist's own names are added as display-names."""
import sys, json, urllib.request
import xml.etree.ElementTree as ET
URL = 'https://raw.githubusercontent.com/kgkaku/IRIB-Live-Channels-Playlist/refs/heads/main/epg.xml'
out, mapf = sys.argv[1], sys.argv[2]
m = json.load(open(mapf, encoding='utf-8'))
try:
    data = urllib.request.urlopen(URL, timeout=60).read()
    root = ET.fromstring(data)
except Exception as e:
    print(f'IRIB feed skipped: {e}', file=sys.stderr); sys.exit(0)
tv = ET.Element('tv'); nch = npr = 0
for c in root.findall('channel'):
    cid = c.get('id')
    if cid not in m: continue
    c.set('id', cid + '.irib')
    have = {d.text for d in c.findall('display-name')}
    pos = len(c.findall('display-name'))
    for n in m[cid]:
        if n not in have:
            d = ET.Element('display-name'); d.text = n; c.insert(pos, d); pos += 1
    tv.append(c); nch += 1
for p in root.findall('programme'):
    cid = p.get('channel')
    if cid not in m: continue
    p.set('channel', cid + '.irib'); tv.append(p); npr += 1
ET.ElementTree(tv).write(out, encoding='utf-8', xml_declaration=True)
print(f'IRIB: {nch} channels, {npr} programmes')
