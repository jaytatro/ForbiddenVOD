#!/usr/bin/env python3
"""Read Nuvio's account-server address and public (anon) key out of Nuvio's official phone APK
(NuvioMobile) and print them as local.properties lines, so sign-in and nuvio.tv addon sync keep
working in the Forbidden Vid phone app. Nothing is stored in this repository."""
import base64, json, re, sys, zipfile

apk = zipfile.ZipFile(sys.argv[1])
blob = b"".join(apk.read(n) for n in apk.namelist() if n.endswith(".dex"))

JWT = rb"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}"


def is_anon(tok: bytes) -> bool:
    part = tok.split(b".")[1].decode()
    try:
        payload = json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))
    except Exception:
        return False
    return payload.get("role") == "anon"


key = url = None
for m in re.finditer(JWT, blob):
    if not is_anon(m.group()):
        continue
    key = m.group().decode()
    # In the phone app the server address is the string stored just before the key.
    before = blob[max(0, m.start() - 200):m.start()]
    urls = re.findall(rb"https://[A-Za-z0-9.\-]+(?=[\x00-\x1f])", before)
    if urls:
        url = urls[-1].decode()
    break

if url is None:
    avatars = re.search(rb"(https://[A-Za-z0-9.\-]+)/storage/v1/object/public/avatars", blob)
    url = avatars.group(1).decode() if avatars else None

fallback = re.search(rb"https://api-[a-z0-9\-]+\.nuvioapp\.space", blob)
if not (url and key):
    sys.exit("Couldn't find Nuvio's account server details in the APK")
print(f"NUVIO_SUPABASE_URL={url}")
print(f"NUVIO_SUPABASE_ANON_KEY={key}")
print(f"NUVIO_SUPABASE_FALLBACK_URL={fallback.group().decode() if fallback else ''}")
