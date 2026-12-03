#!/usr/bin/env python3
"""Local Sentinel terrain-image intake, rights audit, group split, CNN train/eval.

No network access, downloads, installs, pretrained weights or paid services.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["image_path","source_page_url","source_file_url","source_name","dataset_version",
          "creator","license_name","license_url","license_status","attribution",
          "rights_evidence_path","third_party_rights_review","source_group_id","label",
          "label_status","label_reviewer","ground_truth_basis","split","sha256","notes"]
ALLOWED_LICENSES = {"CC0-1.0","CC-BY-4.0","PUBLIC-DOMAIN"}
ALLOWED_SPLITS = {"train","validation","test"}
IMAGE_EXTS = {".jpg",".jpeg",".png",".bmp",".webp",".tif",".tiff"}

def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def read_rows(path: Path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        missing=set(FIELDS)-set(reader.fieldnames or [])
        if missing: raise ValueError("manifest missing columns: "+", ".join(sorted(missing)))
        return list(reader)

def write_rows(path: Path, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(rows)

def safe_file(rel: str, base: Path) -> Path:
    p=(base/rel).resolve()
    p.relative_to(base.resolve())
    return p

def intake(images: Path, manifest: Path):
    images=images.resolve()
    if not images.is_dir(): raise ValueError(f"image directory not found: {images}")
    rows=read_rows(manifest) if manifest.exists() else []
    known={r.get("image_path","") for r in rows}
    added=0
    for p in sorted(x for x in images.rglob("*") if x.is_file() and x.suffix.lower() in IMAGE_EXTS):
        rel=p.relative_to(ROOT).as_posix()
        if rel in known: continue
        rows.append({k:"" for k in FIELDS} | {
            "image_path":rel, "sha256":digest(p), "license_status":"pending",
            "third_party_rights_review":"pending", "label_status":"unreviewed",
            "notes":"Intake only: rights and ground truth not approved."
        })
        added+=1
    write_rows(manifest,rows)
    print(f"Intake rows added: {added}; total manifest rows: {len(rows)}")
    print("No rights, labels or dataset eligibility were approved.")

def audit(manifest: Path, require_ready: bool):
    rows=read_rows(manifest); errors=[]; pending=0; hashes={}; groups=defaultdict(set)
    ready=[]
    for n,r in enumerate(rows,start=2):
        if not r.get("image_path","").strip(): continue
        try: p=safe_file(r["image_path"],ROOT)
        except ValueError: errors.append(f"line {n}: image path escapes repository root"); continue
        if not p.is_file(): errors.append(f"line {n}: image missing: {r['image_path']}"); continue
        actual=digest(p)
        if actual != (r.get("sha256") or "").strip().lower():
            errors.append(f"line {n}: SHA-256 missing/mismatch"); continue
        if actual in hashes: errors.append(f"line {n}: duplicate image content (also line {hashes[actual]})")
        hashes[actual]=n
        required=("source_page_url","source_file_url","source_name","dataset_version","creator",
                  "license_name","license_url","attribution","rights_evidence_path",
                  "source_group_id","label","label_reviewer","ground_truth_basis")
        missing=[k for k in required if not (r.get(k) or "").strip()]
        if missing: pending+=1; print(f"PENDING line {n}: missing "+", ".join(missing)); continue
        if r["license_name"] not in ALLOWED_LICENSES or r["license_status"]!="approved":
            pending+=1; print(f"PENDING line {n}: licence not approved/on allowlist"); continue
        if r["third_party_rights_review"]!="clear" or r["label_status"]!="human_verified":
            pending+=1; print(f"PENDING line {n}: rights review or label verification incomplete"); continue
        if r.get("split","") not in ("",*ALLOWED_SPLITS):
            errors.append(f"line {n}: invalid split {r.get('split')}")
        ready.append(r)
        if r.get("split"): groups[r["source_group_id"]].add(r["split"])
    for group,splits in groups.items():
        if len(splits)>1: errors.append(f"source group leakage: {group} appears in {sorted(splits)}")
    print(f"Rows: {len(rows)} | ready: {len(ready)} | pending: {pending} | errors: {len(errors)}")
    for e in errors: print("ERROR: "+e)
    if errors or (require_ready and pending): return 2
    return 0

def split_groups(manifest: Path, seed: int):
    rows=read_rows(manifest); groups=defaultdict(list)
    for i,r in enumerate(rows):
        if not r.get("image_path","").strip(): continue
        if r.get("license_status")!="approved" or r.get("label_status")!="human_verified":
            raise ValueError(f"row {i+2}: rights and labels must be approved before splitting")
        if not r.get("source_group_id","").strip() or not r.get("label","").strip():
            raise ValueError(f"row {i+2}: source_group_id and label required")
        if r.get("split","").strip(): raise ValueError(f"row {i+2}: split already assigned; refusing overwrite")
        groups[r["source_group_id"]].append(i)
    if len(groups)<3: raise ValueError("at least 3 independent source groups are required for train/validation/test")
    names=list(groups); random.Random(seed).shuffle(names)
    # Greedy group assignment balances image counts; proportions are approximate.
    targets=[.70*len(rows),.15*len(rows),.15*len(rows)]
    counts=[0,0,0]; assignment={}
    for name in sorted(names,key=lambda x:len(groups[x]),reverse=True):
        idx=max(range(3),key=lambda j:(targets[j]-counts[j])/max(targets[j],1))
        assignment[name]=("train","validation","test")[idx]; counts[idx]+=len(groups[name])
    for name,idxs in groups.items():
        for i in idxs: rows[i]["split"]=assignment[name]
    out=manifest.with_name(manifest.stem+"_split.csv")
    write_rows(out,rows)
    print("Split counts: "+json.dumps(dict(Counter(r["split"] for r in rows if r.get("image_path")))))
    print(f"Group-safe split written: {out}")

def train_eval(manifest: Path, epochs: int, batch_size: int, seed: int, output: Path):
    try:
        import torch
        from torch import nn
        from torch.utils.data import Dataset, DataLoader
        from PIL import Image
        import numpy as np
    except ImportError as e:
        raise RuntimeError(f"local dependency missing ({e}); no packages were installed") from e
    rows=[r for r in read_rows(manifest) if r.get("image_path","").strip()]
    if not rows: raise ValueError("manifest has no image rows")
    for r in rows:
        if r.get("license_status")!="approved" or r.get("label_status")!="human_verified":
            raise ValueError("training blocked: every image must have approved rights and human-verified label")
        if r.get("split") not in ALLOWED_SPLITS: raise ValueError("training blocked: run group split first")
        p=safe_file(r["image_path"],ROOT)
        if not p.is_file() or digest(p)!=(r.get("sha256") or "").lower(): raise ValueError("image missing or SHA-256 mismatch")
    split_groups=defaultdict(set)
    for r in rows: split_groups[r["source_group_id"]].add(r["split"])
    if any(len(v)>1 for v in split_groups.values()): raise ValueError("source-group leakage detected")
    classes=sorted({r["label"] for r in rows}); mapping={c:i for i,c in enumerate(classes)}
    if len(classes)<2: raise ValueError("at least two label classes required")
    by_split={s:[r for r in rows if r["split"]==s] for s in ALLOWED_SPLITS}
    if any(not by_split[s] for s in ALLOWED_SPLITS): raise ValueError("train, validation and test must all be non-empty")
    if any({r["label"] for r in by_split[s]}!=set(classes) for s in ALLOWED_SPLITS):
        raise ValueError("each split must contain every class; gather more independent source groups or revise grouping")
    torch.manual_seed(seed); np.random.seed(seed); random.seed(seed)
    class ImgDataset(Dataset):
        def __init__(self, items): self.items=items
        def __len__(self): return len(self.items)
        def __getitem__(self,i):
            r=self.items[i]
            with Image.open(safe_file(r["image_path"],ROOT)) as im:
                im=im.convert("RGB").resize((128,128))
                x=np.asarray(im,dtype=np.float32)/255.0
            x=torch.from_numpy(x).permute(2,0,1)
            return x,mapping[r["label"]]
    class SmallCNN(nn.Module):
        def __init__(self,n):
            super().__init__()
            self.features=nn.Sequential(
                nn.Conv2d(3,16,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
                nn.Conv2d(16,32,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
                nn.Conv2d(32,64,3,padding=1),nn.ReLU(),nn.AdaptiveAvgPool2d((1,1)))
            self.head=nn.Sequential(nn.Flatten(),nn.Linear(64,n))
        def forward(self,x): return self.head(self.features(x))
    loaders={s:DataLoader(ImgDataset(by_split[s]),batch_size=batch_size,shuffle=(s=="train")) for s in ALLOWED_SPLITS}
    model=SmallCNN(len(classes)); opt=torch.optim.Adam(model.parameters(),lr=1e-3); loss_fn=nn.CrossEntropyLoss()
    history=[]
    for epoch in range(epochs):
        model.train(); total=0; correct=0; loss_sum=0
        for x,y in loaders["train"]:
            opt.zero_grad(); logits=model(x); loss=loss_fn(logits,y); loss.backward(); opt.step()
            loss_sum+=loss.item()*len(y); correct+=(logits.argmax(1)==y).sum().item(); total+=len(y)
        model.eval(); val_correct=0; val_total=0
        with torch.no_grad():
            for x,y in loaders["validation"]:
                logits=model(x); val_correct+=(logits.argmax(1)==y).sum().item(); val_total+=len(y)
        history.append({"epoch":epoch+1,"train_loss":loss_sum/total,"train_accuracy":correct/total,
                        "validation_accuracy":val_correct/val_total})
    # Test exactly once after training/epoch selection; no test-set tuning.
    model.eval(); y_true=[]; y_pred=[]
    with torch.no_grad():
        for x,y in loaders["test"]:
            pred=model(x).argmax(1).tolist(); y_pred.extend(pred); y_true.extend(y.tolist())
    cm=[[0 for _ in classes] for _ in classes]
    for a,b in zip(y_true,y_pred): cm[a][b]+=1
    per_class={}
    for i,c in enumerate(classes):
        tp=cm[i][i]; fp=sum(cm[j][i] for j in range(len(classes)) if j!=i)
        fn=sum(cm[i][j] for j in range(len(classes)) if j!=i)
        precision=tp/(tp+fp) if tp+fp else 0.0; recall=tp/(tp+fn) if tp+fn else 0.0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
        per_class[c]={"precision":precision,"recall":recall,"f1":f1,"support":sum(cm[i])}
    accuracy=sum(cm[i][i] for i in range(len(classes)))/len(y_true)
    output=output.resolve(); output.mkdir(parents=True,exist_ok=True)
    torch.save({"state_dict":model.state_dict(),"classes":classes,"input_size":[128,128]},output/"sentinel_surface_cnn.pt")
    report={"task":"terrain_surface_appearance_classification","classes":classes,"class_to_index":mapping,
            "counts":{s:len(by_split[s]) for s in ALLOWED_SPLITS},"test_accuracy":accuracy,
            "per_class":per_class,"confusion_matrix":cm,"history":history,
            "seed":seed,"epochs":epochs,"model":"small CNN trained from random initialization",
            "limitations":["not a traversability or traction model","not Sentinel robot-camera validation",
                           "dataset/domain shift must be evaluated","test set used only for final evaluation"]}
    (output/"metrics.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"test_accuracy":accuracy,"per_class":per_class,"output":str(output)},indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("intake"); a.add_argument("--images",type=Path,required=True); a.add_argument("--manifest",type=Path,default=ROOT/"sentinel-perception/manifest.csv")
    a=sub.add_parser("audit"); a.add_argument("--manifest",type=Path,default=ROOT/"sentinel-perception/manifest.csv"); a.add_argument("--require-ready",action="store_true")
    s=sub.add_parser("split"); s.add_argument("--manifest",type=Path,default=ROOT/"sentinel-perception/manifest.csv"); s.add_argument("--seed",type=int,default=89)
    t=sub.add_parser("train-eval"); t.add_argument("--manifest",type=Path,required=True); t.add_argument("--epochs",type=int,default=20); t.add_argument("--batch-size",type=int,default=16); t.add_argument("--seed",type=int,default=89); t.add_argument("--output",type=Path,default=ROOT/"runs/sentinel-perception")
    r=sub.add_parser("run",help="intake, rights/label gate, split, train and held-out test")
    r.add_argument("--images",type=Path,required=True); r.add_argument("--manifest",type=Path,default=ROOT/"sentinel-perception/manifest.csv")
    r.add_argument("--epochs",type=int,default=20); r.add_argument("--batch-size",type=int,default=16); r.add_argument("--seed",type=int,default=89)
    r.add_argument("--output",type=Path,default=ROOT/"runs/sentinel-perception")
    x=p.parse_args()
    try:
        if x.cmd=="intake": intake(x.images,x.manifest)
        elif x.cmd=="audit": return audit(x.manifest,x.require_ready)
        elif x.cmd=="split": split_groups(x.manifest,x.seed)
        elif x.cmd=="train-eval": train_eval(x.manifest,x.epochs,x.batch_size,x.seed,x.output)
        elif x.cmd=="run":
            intake(x.images,x.manifest)
            status=audit(x.manifest,True)
            if status: return status
            split_groups(x.manifest,x.seed)
            train_eval(x.manifest.with_name(x.manifest.stem+"_split.csv"),x.epochs,x.batch_size,x.seed,x.output)
        return 0
    except Exception as e:
        print(f"BLOCKED: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
