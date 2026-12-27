"""lapart.py : the Latin parts written to upload/"""
import latin as L, common as c, onerun, sys
PART = {"zij-la": (90, 240), "com-la": (240, 417), "pre-la": (10, 90), "int-la": (417, 449), "not-la": (638, 768), "glo-la": (768, 808), "ind-la": (808, 863)}
def build(only=None):
    T = {}
    for n, (a, b) in PART.items():
        if only and n not in only: continue
        o, A = L.run(a, b); o = L.trim(o) if n != "zij-la" else o; o = (L.heads if n == "zij-la" else L.heads_com if n == "com-la" else L.heads_gen)(o); T[n] = L.put_notes(L.render(o), A)
    if "com-la" in T: T["zij-la"] = L.to_com(T["zij-la"])
    for n in T: (c.UP / (n + ".tex")).write_bytes(onerun.run(n, L.finish(T[n])).encode())
    print("Latin", {k: (len(v), str(v[:9])[:500]) for k, v in L.REPORT.items() if k not in ("running guillemet", "quotation goes on in a new paragraph", "open quotation")}); return list(T)
