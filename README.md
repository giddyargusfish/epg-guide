# epg-guide

Daily XMLTV guide for every channel in [iptv-org/epg](https://github.com/iptv-org/epg).

- Guide (gzip): https://epg-guide.giddyargusfish.workers.dev/guide.xml.gz
- Guide (plain): https://epg-guide.giddyargusfish.workers.dev/guide.xml
- Direct: https://github.com/giddyargusfish/epg-guide/releases/download/latest/guide.xml.gz

`.github/workflows/grab.yml` runs every day at 21:00 UTC: one job per site, merged by `scripts/merge.py`, published to the `latest` release. `worker/` is the Cloudflare Worker that serves the link.
