"""Merge per-site XMLTV files into one guide. Adds the playlist's own channel names as extra display-names."""
import sys, os, glob, json
import xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
names = json.load(open(sys.argv[3], encoding='utf-8')) if len(sys.argv) > 3 else {}
# Optional previous guide: supplies only the channels that no new file covers.
base = sys.argv[4] if len(sys.argv) > 4 else None
files = sorted(glob.glob(os.path.join(src, '*.xml')))
fresh = set()
if base:
    for f in files:
        try:
            for ev, el in ET.iterparse(f, events=('end',)):
                if el.tag == 'programme':
                    fresh.add(el.get('channel'))
                el.clear()
        except ET.ParseError:
            pass
    files.append(base)
seen = set(); progs = 0
with open(out, 'w', encoding='utf-8') as w:
    w.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="iptv-org/epg via epg-guide">\n')
    for phase in ('channel', 'programme'):
        for f in files:
            try:
                for ev, el in ET.iterparse(f, events=('end',)):
                    if el.tag not in ('channel', 'programme'):
                        continue
                    if el.tag != phase:
                        el.clear(); continue
                    if f == base and el.get('id' if phase == 'channel' else 'channel') in fresh:
                        # The new file replaces this channel; add its entry from there.
                        el.clear(); continue
                    if phase == 'channel':
                        cid = el.get('id')
                        if cid in seen:
                            el.clear(); continue
                        seen.add(cid)
                        have = {d.text for d in el.findall('display-name')}
                        pos = len(el.findall('display-name'))
                        for n in names.get(cid, []):
                            if n not in have:
                                d = ET.Element('display-name'); d.text = n
                                el.insert(pos, d); pos += 1; have.add(n)
                    else:
                        progs += 1
                    w.write(ET.tostring(el, encoding='unicode') + '\n')
                    el.clear()
            except ET.ParseError as e:
                print(f'skip {f} ({phase}): {e}', file=sys.stderr)
    w.write('</tv>\n')
print(f'{len(files)} site files, {len(seen)} channels, {progs} programmes')
