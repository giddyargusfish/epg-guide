"""Merge per-site XMLTV files into one guide, streaming, deduping channels by id."""
import sys, os, glob, re
import xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(src, '*.xml')))
seen = set()
with open(out, 'w', encoding='utf-8') as w:
    w.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv date="" generator-info-name="iptv-org/epg via epg-guide">\n')
    for phase in ('channel', 'programme'):
        for f in files:
            try:
                for ev, el in ET.iterparse(f, events=('end',)):
                    if el.tag != phase:
                        if el.tag in ('channel', 'programme'):
                            el.clear()
                        continue
                    if phase == 'channel':
                        cid = el.get('id')
                        if cid in seen:
                            el.clear(); continue
                        seen.add(cid)
                    w.write(ET.tostring(el, encoding='unicode'))
                    el.clear()
            except ET.ParseError as e:
                print(f'skip {f} ({phase}): {e}', file=sys.stderr)
    w.write('</tv>\n')
print(f'{len(files)} site files, {len(seen)} channels')
