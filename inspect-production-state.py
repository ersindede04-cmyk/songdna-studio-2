import pathlib,re,sys
root=pathlib.Path(sys.argv[1])
files=[root/"app.js"]
patterns=re.compile(r"akıllı|akilli|smart.?production|production.?mode|productionMode|fusion|füzyon|2.?üretim|second.?production|traditional|geleneksel|modern|vocal|vokal|ad.?lib|adlib|technique|teknik|default|varsayılan|varsayilan|restore|reset|preset|music.?dna|musicDNA",re.I)
out=["STAGE295 APP.JS PRODUCTION STATE AUDIT",""]
for p in files:
    if not p.is_file(): raise SystemExit("app.js missing")
    lines=p.read_text(encoding="utf-8").splitlines()
    hits=[i for i,line in enumerate(lines) if patterns.search(line)]
    out.append(f"FILE {p.name}; total lines={len(lines)}; matching lines={len(hits)}")
    # Keep all direct matches, with two lines of context, merging adjacent ranges.
    ranges=[]
    for i in hits:
        a=max(0,i-2); b=min(len(lines),i+3)
        if ranges and a<=ranges[-1][1]: ranges[-1]=(ranges[-1][0],max(ranges[-1][1],b))
        else: ranges.append((a,b))
    for a,b in ranges[:95]:
        out.append(f"--- lines {a+1}-{b} ---")
        out.extend(f"{j+1}: {lines[j][:700]}" for j in range(a,b))
report="\n".join(out)+"\n"
(root/"STAGE295_PRODUCTION_STATE_AUDIT.txt").write_text(report,encoding="utf-8")
print(report[:30000])
