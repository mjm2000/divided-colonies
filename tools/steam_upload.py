#!/usr/bin/env python3
"""Upload a folder to the Steam Workshop of EU4 through the running Steam client.
  steam_upload.py --id ID|new --folder DIR --preview JPG --title T --desc FILE --tags a,b --note TEXT --visibility public|friends|hidden [--needs ID]
"""
import argparse, ctypes as c, os, sys, time
p = argparse.ArgumentParser()
for a in "id folder preview title desc tags note visibility needs".split(): p.add_argument("--" + a)
A = p.parse_args(); APP = 236850
LIB = os.path.expanduser("~/.local/share/Steam/steamapps/common/Europa Universalis IV/libsteam_api.so")
os.environ["SteamAppId"] = os.environ["SteamGameId"] = str(APP)
S = c.CDLL(LIB); vp, u64, u32, b, s = c.c_void_p, c.c_uint64, c.c_uint32, c.c_bool, c.c_char_p
def f(n, res, *args):
    x = getattr(S, n); x.restype = res; x.argtypes = args; return x
if not f("SteamAPI_Init", b)(): sys.exit("Steam did not answer: is it running and logged in?")
ugc = f("SteamAPI_SteamUGC_v016", vp)(); ut = f("SteamAPI_SteamUtils_v010", vp)()
U = lambda n, res, *a: f("SteamAPI_ISteamUGC_" + n, res, vp, *a)
done = f("SteamAPI_ISteamUtils_IsAPICallCompleted", b, vp, u64, c.POINTER(b))
result = f("SteamAPI_ISteamUtils_GetAPICallResult", b, vp, u64, vp, c.c_int, c.c_int, c.POINTER(b))
run = f("SteamAPI_RunCallbacks", None)
def wait(call, T, cb, limit):
    bad = b(); t = time.time()
    while not done(ut, call, c.byref(bad)):
        run(); time.sleep(.2)
        if time.time() - t > limit: sys.exit("no answer from Steam in time")
    r = T()
    if not result(ut, call, c.byref(r), c.sizeof(r), cb, c.byref(bad)) or bad.value: sys.exit(f"Steam call {cb} failed")
    return r
class Created(c.Structure): _pack_ = 4; _fields_ = [("res", c.c_int), ("id", u64), ("legal", b)]
class Sent(c.Structure): _pack_ = 4; _fields_ = [("res", c.c_int), ("legal", b), ("id", u64)]
class Dep(c.Structure): _pack_ = 4; _fields_ = [("res", c.c_int), ("a", u64), ("b", u64)]
class Tags(c.Structure): _fields_ = [("p", c.POINTER(s)), ("n", c.c_int32)]
if A.id == "new":
    r = wait(U("CreateItem", u64, u32, c.c_int)(ugc, APP, 0), Created, 3403, 60)
    if r.res != 1: sys.exit(f"could not create an item: result {r.res}")
    A.id = str(r.id); print("created", A.id, "agreement needed" if r.legal else "", flush=True)
item = int(A.id)
h = U("StartItemUpdate", u64, u32, u64)(ugc, APP, item)
def put(n, v, t=s):
    if not U(n, b, u64, t)(ugc, h, v): sys.exit(n + " was refused")
if A.title: put("SetItemTitle", A.title.encode())
if A.desc:
    d = open(A.desc, encoding="utf-8").read().encode(); assert len(d) < 8000, len(d); put("SetItemDescription", d)
if A.visibility: put("SetItemVisibility", {"public": 0, "friends": 1, "hidden": 2}[A.visibility], c.c_int)
if A.tags:
    t = [x.encode() for x in A.tags.split(",")]; arr = (s * len(t))(*t); put("SetItemTags", c.byref(Tags(arr, len(t))), vp)
if A.folder: put("SetItemContent", os.path.abspath(A.folder).encode())
if A.preview: put("SetItemPreview", os.path.abspath(A.preview).encode())
r = wait(U("SubmitItemUpdate", u64, u64, s)(ugc, h, (A.note or "").encode()), Sent, 3404, 900)
print("update result", r.res, "(1 = ok)", "agreement needed" if r.legal else "")
if A.needs and r.res == 1:
    d = wait(U("AddDependency", u64, u64, u64)(ugc, item, int(A.needs)), Dep, 3412, 60); print("requirement result", d.res)
f("SteamAPI_Shutdown", None)(); sys.exit(0 if r.res == 1 else 1)
