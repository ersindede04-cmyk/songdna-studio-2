import pathlib,re,sys
root=pathlib.Path(sys.argv[1])
patterns=re.compile(r"smart.?production|intelligent.?production|akıllı.?üretim|akilli.?uretim|fusion|füzyon|production.?mode|productionMode|vocal|vokal|ad.?lib|adlib|technique|teknik|traditional|geleneksel|modern|music.?dna|musicDNA",re.I)
skip={".git","node_modules",".gradle","build","dist"}
files=[]
for p in root.rglob("*.js"):
    if any(part in skip for part in p.relative_to(root).parts): continue
    try: lines=p.read_text(encoding="utf-8").splitlines()
    except Exception: continue
    for i,line in enumerate(lines):
        if patterns.search(line):
            files.append((p.relative_to(root).as_posix(),i+1,lines[max(0,i-2):min(len(lines),i+3)]))
            if len(files)>=110: break
    if len(files)>=110: break
out=["STAGE295 PRODUCTION STATE AUDIT","Root: "+str(root),"Matched contexts: "+str(len(files)),""]
for name,n,ctx in files:
    out.append(f"--- {name}:{n} ---")
    start=max(1,n-2)
    out.extend(f"{start+j}: {line[:500]}" for j,line in enumerate(ctx))
report="\\n".join(out)+"\\n"
(root/"STAGE295_PRODUCTION_STATE_AUDIT.txt").write_text(report,encoding="utf-8")
print(report[:24000])
