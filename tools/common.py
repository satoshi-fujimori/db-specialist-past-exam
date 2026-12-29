"""解答JSONを組み立てる補助関数と、解答例PDFとの突き合わせ。必要: Python 3、poppler(pdftotext)"""
import json,re,subprocess,unicodedata
def A(spec):  # "name:P|name:F|name"
    m={"P":"PK","F":"FK","":"NONE"}
    return [{"name":s.partition(":")[0],"key":m[s.partition(":")[2]]} for s in spec.split("|")]
def T(id,*ans,limit=None,label=None,choices=None):
    cfg={}
    if label: cfg["label"]=label
    if limit: cfg["max_length"]=limit
    if choices: cfg["choices"]=choices
    return {"id":id,"input_type":"select" if choices else "text","config":cfg,"answer":list(ans)}
def R(id,entities,many="",one="",subs=(),blank_new=None):
    rels=[]
    for typ,s in (("ONE_TO_MANY",many),("ONE_TO_ONE",one)):
        for p in s.split():
            f,t=p.split(">" if ">" in p else "-"); rels.append({"from":f,"line_type":typ,"to":t})
    for f,t,g in subs: rels.append({"from":f,"line_type":"SUPER_SUB","to":t,"subtype_group":g})
    cfg={"entity_choices":entities.split(),"line_types":["ONE_TO_ONE","ONE_TO_MANY","SUPER_SUB"]}
    q={"id":id,"input_type":"relationship","config":cfg,"answer":rels}
    if blank_new:
        cfg["new_entity_count"]=len(blank_new); q["answer_entities"]=blank_new
    return q
def S(id,blanks):
    return {"id":id,"input_type":"schema","config":{"key_types":["NONE","PK","FK"]},
            "answer":[{"label":k,"answer":A(v)} for k,v in blanks]}
def D(id,rels):
    return {"id":id,"input_type":"relation_define","config":{"key_types":["NONE","PK","FK"]},
            "answer":[{"relation":n,"attributes":A(v)} for n,v in rels]}
def problem(year,term,sec,num,pdf,pages,qs):
    pre=f"{year}-{sec}-Q{num}-"
    for q in qs: q["id"]=pre+q["id"]
    jp={"PM1":"午後Ⅰ","PM2":"午後Ⅱ"}[sec]
    y=int(year[1:]); era=("令和" if year[0]=="R" else "平成")
    return {"source":f"出典：{era}{y}年度 {term} データベーススペシャリスト試験 {jp} 問{num}（IPA）",
      "exam":{"year":year,"term":term,"category":"DB","section":sec,"number":num},
      "question_pdf":pdf,"pages":{"notation_rules":[3,4,5],"question":pages},"questions":qs}
def norm(s): return re.sub(r"[\s□]","",unicodedata.normalize("NFKC",s))
def check(problems,ans_pdfs):
    text="".join(norm(subprocess.run(["pdftotext","-enc","UTF-8","-layout",str(p),"-"],capture_output=True,text=True,encoding="utf-8",check=True).stdout) for p in ans_pdfs)
    ids=[q["id"] for p in problems for q in p["questions"]]
    assert len(ids)==len(set(ids)),"dup id"
    missing=[]
    def chk(s,w):
        if norm(s) not in text: missing.append((w,s))
    for p in problems:
        for q in p["questions"]:
            t=q["input_type"]; a=q["answer"]
            if t=="relationship":
                c=set(q["config"]["entity_choices"])|set(q.get("answer_entities",[]))
                for r in a: assert r["from"] in c and r["to"] in c,(q["id"],r)
                for e in c: chk(e,q["id"]) if len(e)>1 else None
            elif t in("schema","relation_define"):
                for b in a:
                    for x in b.get("answer",b.get("attributes")): chk(x["name"],q["id"])
            else:
                for s in a: chk(s,q["id"])
                if "choices" in q["config"]: assert set(a)<=set(q["config"]["choices"]),q["id"]
    return len(ids),missing
