"""Inventory source documents and identify duplicate research files by content."""
from pathlib import Path
from collections import defaultdict
import hashlib,json
from zipfile import ZipFile
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
def inventory(root=ROOT):
    groups=defaultdict(list)
    for p in sorted(root.rglob("*.pdf")):
        if ".git" in p.parts:continue
        groups[hashlib.sha256(p.read_bytes()).hexdigest()].append(str(p.relative_to(root)))
    return {"pdf_files":sum(map(len,groups.values())),"distinct_pdf_content":len(groups),"duplicate_groups":[v for v in groups.values() if len(v)>1]}
def text_paragraphs(path):
    with ZipFile(path) as z:xml=ET.fromstring(z.read("word/document.xml"))
    ns={"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    return ["".join(t.text or "" for t in p.findall(".//w:t",ns)).strip() for p in xml.findall(".//w:p",ns)]
if __name__=="__main__":
    report=inventory();out=ROOT/"results";out.mkdir(exist_ok=True)
    paras=[s for s in text_paragraphs(ROOT/"SECTION B.docx") if s]
    report["review_paragraph_count"]=len(paras)
    (out/"inventory.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    for p in paras:
        if not any(s in p.lower() for s in ["student","university","registration","email","onyiriuba"]):
            if any(s in p.lower() for s in ["research","method","predict","model","data","football","reference"]):
                print("REVIEW_EXCERPT",p[:350])
