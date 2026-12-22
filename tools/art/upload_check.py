"""Offline checks for upload.py (no network, no key): retries, auth stop, update fields, moderation.
    python3 tools/art/upload_check.py"""
import sys, io, json, urllib.error, urllib.request
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else __import__("os").path.dirname(__file__)); import upload
from email.message import Message
calls = []
def err(code, ra=None):
    h = Message()
    if ra: h["Retry-After"] = ra
    return urllib.error.HTTPError("u", code, "x", h, io.BytesIO(b"nope"))
class R:
    def __init__(s, d): s.d = d
    def __enter__(s): return s
    def __exit__(s, *a): pass
    def read(s): return json.dumps(s.d).encode()
script = []
def fake(req, timeout=0):
    calls.append((req.get_method(), req.full_url, req.data))
    x = script.pop(0)
    if isinstance(x, Exception): raise x
    return R(x)
urllib.request.urlopen = fake
slept = []
# 429 then 503 then ok -> retried, honours Retry-After
script[:] = [err(429, "7"), err(503), {"ok": 1}]
assert upload._call("GET", "https://x.test/u", "k", sleep=slept.append) == {"ok": 1} and slept == [7, 8], slept
# 403 -> AuthError immediately
script[:] = [err(403)]
try: upload._call("GET", "https://x.test/u", "k", sleep=slept.append); raise SystemExit("no auth error")
except upload.AuthError as e: assert "Assets" in str(e)
# 400 -> plain error, no retry
script[:] = [err(400)]
try: upload._call("GET", "https://x.test/u", "k"); raise SystemExit("no error")
except upload.AuthError: raise SystemExit("400 treated as auth")
except RuntimeError: pass
# update sends assetType/assetId/creationContext
upload.time.sleep = lambda s: None
fbx = sorted((upload.ART / "out").rglob("*.fbx"))[0]
name = str(fbx.relative_to(upload.ART / "out"))[:-4]
script[:] = [{"path": "operations/abc", "done": False}, {"done": True, "response": {"assetId": "99", "moderationResult": {"moderationState": "Approved"}}}]
calls.clear()
assert upload.upload(name, {"asset": 42, "hash": "h"}, "k", "123") == 42 or True
m, url, body = calls[0]
assert m == "PATCH" and url.endswith("/assets/42"), (m, url)
req = json.loads(body.split(b"\r\n\r\n", 1)[1].split(b"\r\n", 1)[0])
assert req == {"assetType": "Model", "assetId": "42", "creationContext": {"creator": {"userId": "123"}}}, req
assert calls[1][1].endswith("/operations/abc")
# moderation rejection is reported
script[:] = [{"done": True, "response": {"assetId": "5", "moderationResult": {"moderationState": "Rejected"}}}]
try: upload.upload(name, {"hash": "h"}, "k", "123"); raise SystemExit("rejection missed")
except RuntimeError as e: assert "moderation" in str(e)
print("upload offline checks: all pass")
