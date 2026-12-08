"""Optional: run from donse-publish after obtaining permission to host DONSE photos."""
from pathlib import Path
from urllib.request import Request, urlopen
import time
root = Path(__file__).resolve().parent
assets = root / 'assets'; assets.mkdir(exist_ok=True)
photos = {
    'donse-hotel-night.webp': 'https://donse.donsegroup.com/storage/media/image/2026/10/d7493c2b-190e-4abd-9537-c7c6c520fae4/original_webp.webp',
    'donse-hotel-day.webp': 'https://donse.donsegroup.com/storage/media/image/2026/10/95bf9150-0b6f-496f-a5c9-112b77592a17/original_webp.webp',
}
for name, url in photos.items():
    for i in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent':'Mozilla/5.0','Accept':'image/webp,image/*'}),timeout=15) as res:
                data=res.read(20_000_001)
            if len(data)>20_000_000 or len(data)<500 or data[:4]!=b'RIFF' or data[8:12]!=b'WEBP': raise ValueError('Not a valid WebP response')
            target=assets/name; tmp=target.with_suffix('.tmp'); tmp.write_bytes(data); tmp.replace(target)
            print('OK',name,len(data)); break
        except Exception as exc:
            print('FAILED',name,i+1,exc); time.sleep(1)
    else: print('Remote fallback remains enabled:',name)
print('Done. Publish successful assets only; keep DONSE attribution.')
