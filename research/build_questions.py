"""Phase 3: question bank -> questions.json
Answer model: each chosen option gives an *observation* of the user's value (0..1) on one or more trait
dimensions. The engine keeps, per dimension, a precision-weighted mean (prior 0.5, weight 1) — a simple
Bayesian/IRT-style estimate with a confidence that grows with evidence.
Types: likert | choice | forced (ipsative pair) | dealbreaker | priority | context | tiebreak
"""
HERE = __import__("pathlib").Path(__file__).resolve().parent
import json, math

LIKERT = ["Strongly disagree","Disagree","Neutral","Agree","Strongly agree"]
LV = [0.05,0.28,0.5,0.72,0.95]
Q = []

def L(id, text, dims, gate=None, pair=None, w=1.0):
    """dims: {dim: +1 | -1}. -1 = reverse-keyed."""
    opts=[]
    for i,lab in enumerate(LIKERT):
        eff={d:(LV[i] if s>0 else 1-LV[i]) for d,s in dims.items()}
        # Neutral carries little information
        opts.append({"label":lab,"effect":eff,"weight":w*(0.4 if i==2 else 1.0)})
    Q.append({"id":id,"type":"likert","text":text,"dims":list(dims),"keyed":dims,"options":opts,"gate":gate,"pair":pair})

def C(id, text, options, gate=None, typ="choice", w=1.0):
    Q.append({"id":id,"type":typ,"text":text,"dims":sorted({d for _,e in options for d in e}),
              "options":[{"label":l,"effect":e,"weight":w} for l,e in options],"gate":gate})

def F(id, a, b):
    """Forced choice between two equally attractive anchors (reduces 'answer what sounds good')."""
    (la,da),(lb,db)=a,b
    C(id,"If you could only keep one, which matters more?",
      [(la,{da:.9,db:.3}),("Both equally",{da:.6,db:.6}),(lb,{db:.9,da:.3})],typ="forced",w=1.2)

G = lambda dim,op,v: {"dim":dim,"op":op,"v":v}

# ---------------- CONTEXT ----------------
Q.append({"id":"ctx_years","type":"context","key":"years","text":"How many years of professional tech experience do you have?",
  "options":[{"label":"0–2","value":1},{"label":"3–5","value":4},{"label":"6–9","value":7},{"label":"10–14","value":12},{"label":"15+","value":16}]})
Q.append({"id":"ctx_market","type":"context","key":"market","text":"Which job market are you aiming for?",
  "options":[{"label":"Philippines (local employers)","value":"PH"},{"label":"Global / remote for foreign companies","value":"Global"},{"label":"Both","value":"Both"}]})
Q.append({"id":"ctx_pivot","type":"context","key":"pivot","text":"How big a career change are you open to right now?",
  "options":[{"label":"Small step — use what I already know","value":0.2},{"label":"Moderate — some new skills are fine","value":0.5},{"label":"Big pivot — I'll retrain if it's the right fit","value":0.9}]})

Q.append({"id":"ctx_ja","type":"context","key":"ja","text":"Do you speak Japanese? Japan-client teams are a big niche in Metro Manila.",
  "options":[{"label":"No","value":0},{"label":"Learning (around JLPT N5–N4)","value":1.5},{"label":"JLPT N3 level","value":3},{"label":"JLPT N2 or N1 level","value":4.5}]})

# ---------------- PRIORITIES (AHP-style weights for market factors) ----------------
for key,text in [("pay","High pay"),("demand","Strong future demand for the role"),("remote","Ability to work remotely"),
                 ("ph_presence","Plenty of openings in the Philippines"),("stability","Low risk of the role shrinking or being automated")]:
    Q.append({"id":f"pri_{key}","type":"priority","key":key,"text":f"How important is this to you: {text}?",
      "options":[{"label":"Not important","value":0},{"label":"Somewhat","value":1},{"label":"Important","value":2},{"label":"Critical","value":3}]})

# ---------------- DEALBREAKERS ----------------
for flag,text in [("requires_people_mgmt","managing direct reports (hiring, reviews, coaching)"),
                  ("requires_client_facing","being client- or customer-facing most of the time"),
                  ("heavy_on_call","frequent on-call / night incidents"),
                  ("little_coding","a job with almost no coding"),
                  ("heavy_coding","a job that is mostly coding all day"),
                  ("frequent_travel","frequent travel or on-site client work"),
                  ("variable_income","irregular income (freelance, startup, creator)"),
                  ("mostly_onsite","working mostly on-site in an office")]:
    Q.append({"id":f"db_{flag}","type":"dealbreaker","flag":flag,"text":f"How do you feel about {text}?",
      "options":[{"label":"Hard no","value":"exclude"},{"label":"Prefer not","value":"penalize"},{"label":"Fine with it","value":"ok"},{"label":"I'd like that","value":"bonus"}]})

# ---------------- SKILLS ----------------
L("cod1","I'd happily spend most of a workday writing and debugging code.",{"coding":1},pair="cod2")
L("cod2","I'd gladly stop coding day-to-day if a role gave me more influence.",{"coding":-1,"leadership":1},pair="cod1")
C("cod3","Ideally, how much of your week would be hands-on coding?",
  [("Almost none",{"coding":.05}),("About a quarter",{"coding":.3}),("About half",{"coding":.55}),("Most of it",{"coding":.8}),("Nearly all",{"coding":.97})],w=1.3)
C("free1","You get a free afternoon at work. What do you pick?",
  [("Build a tool or refactor messy code",{"coding":.95,"creativity":.6}),
   ("Dig into data to answer a question",{"data":.9,"coding":.45}),
   ("Talk with users or stakeholders",{"people":.9,"business":.7,"coding":.2}),
   ("Write a design doc or guide",{"writing":.9,"coding":.3}),
   ("Automate or harden infrastructure",{"systems":.9,"coding":.6}),
   ("Sketch a better user experience",{"design":.9,"creativity":.8})])
L("sys1","I enjoy figuring out how servers, networks and cloud services fit together.",{"systems":1},pair="sys2")
L("sys2","I'd rather someone else handle deployment and infrastructure.",{"systems":-1},pair="sys1")
C("sys3","A production app is suddenly slow. What do you want to dig into first?",
  [("The code and queries",{"coding":.85,"systems":.4,"data":.5}),
   ("Infra, network and config",{"systems":.95}),
   ("Metrics and logs to find the pattern",{"data":.85,"systems":.6}),
   ("Who's affected and keeping them informed",{"people":.85,"systems":.25}),
   ("Whether this is an attack",{"security":.9,"systems":.6})])
L("dat1","I like digging into a dataset to find out what's really going on.",{"data":1},pair="dat2")
L("dat2","SQL queries and spreadsheets bore me.",{"data":-1},pair="dat1")
L("mat1","I enjoy statistics, probability or mathematical modeling.",{"math":1},pair="mat2")
L("mat2","I avoid problems that need heavy math.",{"math":-1},pair="mat1")
C("mat3","Which kind of CS subject did you enjoy most?",
  [("Algorithms, math, theory",{"math":.9,"I":.85}),("Operating systems, networks",{"systems":.9,"R":.7}),
   ("Software engineering, projects",{"coding":.85,"C":.6}),("HCI, graphics, design",{"design":.85,"A":.85}),
   ("Databases, data mining",{"data":.85,"C":.6}),("IT management, business systems",{"business":.85,"E":.75}),
   ("Security, cryptography",{"security":.9,"math":.6})])
L("sec1","I naturally think about how a system could be attacked or abused.",{"security":1})
L("sec2","I'd enjoy hunting for vulnerabilities in other people's systems.",{"security":1,"a_ch":1},gate=G("security",">",.45))
L("sec3","Security reviews feel like a chore that slows down real work.",{"security":-1})
L("des1","I notice and care about visual details like spacing, color and typography.",{"design":1,"A":1})
L("des2","I enjoy mapping user flows and figuring out what makes an app easy to use.",{"design":1},gate=G("design",">",.4))
L("des3","I'd rather not be judged on how something looks.",{"design":-1})
L("wri1","I enjoy writing clear docs, guides or proposals.",{"writing":1},pair="wri3")
L("wri2","Explaining technical things to non-technical people energizes me.",{"writing":1,"people":1})
L("wri3","I put off writing documentation as long as I can.",{"writing":-1},pair="wri1")
L("biz1","I care more about the business result than the elegance of the tech.",{"business":1},pair="biz3")
L("biz2","I'm curious how my company makes money and what customers pay for.",{"business":1,"E":1})
L("biz3","Meetings about revenue and KPIs drain me.",{"business":-1},pair="biz1")
C("ml1","How do you want to relate to AI in your next role?",
  [("Build or train the models themselves",{"ml":.95,"math":.75}),
   ("Build products and agents on top of AI models",{"ml":.75,"coding":.85}),
   ("Use AI as a productivity tool, not the focus",{"ml":.3}),
   ("Shape AI strategy, policy or adoption",{"ml":.55,"business":.85,"people":.7}),
   ("Keep AI out of my work as much as possible",{"ml":.05})],w=1.3)
L("ml2","I'd enjoy training, evaluating or fine-tuning models.",{"ml":1},gate=G("ml",">",.45))
L("ml3","Reading AI research and trying new techniques early excites me.",{"ml":1,"I":1},gate=G("ml",">",.45))
L("hw1","I like working with physical devices, circuits or equipment.",{"hardware":1,"R":1})
L("hw2","I'd enjoy code that controls something in the real world (robots, vehicles, sensors).",{"hardware":1},gate=G("hardware",">",.4))

# ---------------- WORK STYLE ----------------
L("ppl1","I prefer days full of conversations over days of solo work.",{"people":1},pair="ppl2")
L("ppl2","After a day of meetings I feel drained.",{"people":-1,"deep_focus":1},pair="ppl1")
C("ppl3","Ideal hours per day in meetings or calls?",
  [("Under 1",{"people":.1,"deep_focus":.9}),("1–2",{"people":.35,"deep_focus":.7}),("3–4",{"people":.65,"deep_focus":.4}),("5 or more",{"people":.9,"deep_focus":.2})],w=1.3)
L("ppl4","I enjoy working directly with customers or clients.",{"people":1,"E":1})
L("lead1","I want to manage people: hiring, coaching, performance reviews.",{"leadership":1,"a_gm":1},pair="lead2")
L("lead2","I'd rather grow as a senior expert than become a manager.",{"leadership":-1,"a_tf":1},pair="lead1")
C("lead3","In five years, which would you most like to be?",
  [("Staff/principal engineer or deep specialist",{"a_tf":.95,"leadership":.15,"coding":.75}),
   ("Engineering or team manager",{"leadership":.85,"a_gm":.8}),
   ("Director / executive",{"leadership":.95,"a_gm":.95,"business":.85}),
   ("Running my own product or company",{"a_ec":.95,"a_au":.95}),
   ("Consultant or advisor to many clients",{"people":.8,"business":.8,"travel":.5}),
   ("A specialist with a calm, balanced life",{"a_ls":.95,"a_se":.7})],w=1.3)
L("foc1","I do my best work in long, uninterrupted blocks.",{"deep_focus":1})
L("foc2","I get restless if I go a few hours without talking to anyone.",{"deep_focus":-1,"people":1})
L("amb1","I like being handed a vague problem and figuring out what to build.",{"ambiguity":1},pair="amb2")
L("amb2","I prefer clear requirements and well-defined tasks.",{"ambiguity":-1,"routine":1},pair="amb1")
C("amb3","A new project lands on your desk. What do you prefer?",
  [("A blank page — I'll define it",{"ambiguity":.9,"creativity":.8}),("A rough brief I can shape",{"ambiguity":.6}),("Detailed specs I can execute well",{"ambiguity":.2,"routine":.7})])
L("onc1","I'm okay being paged at night occasionally if the pay is good.",{"on_call":1})
L("onc2","Firefighting a production incident gives me a rush.",{"on_call":1,"pace":1})
L("onc3","I want my evenings fully protected from work emergencies.",{"on_call":-1,"a_ls":1})
L("trv1","I'd enjoy working on-site at client offices or traveling for work.",{"travel":1})
L("trv2","I'd like regularly meeting clients in person, even outside Metro Manila or abroad.",{"travel":1,"people":1})
C("onc4","Which on-call setup could you live with?",
  [("None at all",{"on_call":.05,"a_ls":.8}),("Business-hours support only",{"on_call":.3}),
   ("A rotation, about one week a month",{"on_call":.65}),("I like being the incident lead",{"on_call":.92,"pace":.8})],w=1.3)
L("hw3","Working in a data center, lab or on a factory floor sounds appealing.",{"hardware":1,"R":1})
L("rou1","I like repeatable processes and checklists.",{"routine":1,"C":1},pair="rou2")
L("rou2","Doing similar tasks every week bores me quickly.",{"routine":-1},pair="rou1")
L("pac1","I thrive when priorities shift fast and things ship every week.",{"pace":1},pair="pac2")
L("pac2","I prefer a steady, predictable pace.",{"pace":-1,"a_se":1},pair="pac1")
L("cre1","I want my work to involve inventing new things, not just executing plans.",{"creativity":1})
L("cre2","I'm happiest improving and maintaining something that already works.",{"creativity":-1,"routine":1})

# ---------------- CAREER ANCHORS (Schein) — forced choice + Likert ----------------
F("anc1",("Being the go-to expert in my field","a_tf"),("Authority to run a team or org","a_gm"))
F("anc2",("Freedom to choose how and when I work","a_au"),("A secure, predictable career","a_se"))
F("anc3",("Building something of my own","a_ec"),("Work that clearly helps people","a_sv"))
F("anc4",("Problems others think are impossible","a_ch"),("A job that fits around my personal life","a_ls"))
F("anc5",("A secure, predictable career","a_se"),("Constant hard challenges","a_ch"))
F("anc6",("Freedom from rules and supervision","a_au"),("Climbing the management ladder","a_gm"))
F("anc7",("Serving a cause I believe in","a_sv"),("Mastering my technical craft","a_tf"))
F("anc8",("Starting a venture, even if risky","a_ec"),("Time for family, health and hobbies","a_ls"))
L("ancL1","I'd take a lower salary for a much more stable employer.",{"a_se":1})
L("ancL2","I often think about starting my own product or business.",{"a_ec":1})
L("ancL3","It matters that my work serves a social good (health, education, public service, climate).",{"a_sv":1,"S":1})
L("ancL4","I get bored once a problem stops being hard.",{"a_ch":1})
L("ancL5","Work-life balance beats a bigger title or paycheck for me.",{"a_ls":1,"v_recognition":-1})
L("ancL6","I dislike being told exactly how to do my work.",{"a_au":1})
L("ancL7","I want to keep going deeper in my technical specialty for years.",{"a_tf":1})

# ---------------- WORK VALUES (O*NET) ----------------
L("val1","Titles, promotions and visible recognition matter to me.",{"v_recognition":1})
L("val2","A friendly, collaborative team matters more to me than the work itself.",{"v_relationships":1})
L("val3","I'd rather work alone on hard problems than spend time building team relationships.",{"v_relationships":-1,"deep_focus":1})
L("val4","Getting promoted fast matters more to me than staying on a team I like.",{"v_recognition":1,"v_relationships":-1})

# ---------------- RIASEC (Holland) — activity preferences ----------------
for i,(d,a,b) in enumerate([
 ("R","Setting up hardware, cabling a lab or fixing devices","Hands-on work you can physically see and touch"),
 ("I","Researching why something works and testing hypotheses","Reading deep technical articles or papers for fun"),
 ("A","Designing something original: an interface, game, visual or story","Work where taste and self-expression matter"),
 ("S","Teaching, mentoring or helping someone learn a skill","Helping a frustrated user finally solve their problem"),
 ("E","Persuading people, pitching ideas or closing a deal","Leading an initiative and owning the results"),
 ("C","Organizing information and keeping records accurate and compliant","Making sure standards are followed and everything is in order")]):
    L(f"ria{d}1",f"I'd enjoy: {a}.",{d:1})
    L(f"ria{d}2",f"I'd enjoy: {b}.",{d:1},gate=None)

# ---------------- TIEBREAKERS (asked only when 2+ cluster members are in the current top candidates) ----------------
T = {
 "mobile":("Which mobile work appeals more?",[("Going deep on one platform (Swift or Kotlin)",["mobile_native"]),("Shipping fast to both with Flutter/React Native",["mobile_cross"])]),
 "infra_ops":("Which ops area appeals most?",[("Linux/Windows servers and core services",["sysadmin"]),("Virtualization, storage and backups",["virtualization_eng"]),("Microsoft 365, devices and end users",["m365_admin"])]),
 "ml_specialty":("Which AI/ML work appeals most?",[("General ML systems in production",["ml_engineer"]),("Language and speech",["nlp_engineer"]),("Images and video",["cv_engineer"]),("Research-grade experiments for products",["applied_scientist"]),("Building the infrastructure behind research",["research_engineer"])]),
 "architecture":("Which architecture area appeals most?",[("Application and software design",["software_architect"]),("Integrations and APIs",["integration_architect"]),("Cloud platforms",["cloud_architect"]),("Data platforms",["data_architect"]),("Security",["security_architect"]),("Networks",["network_architect"])]),
 "erp_crm":("Which enterprise platform world appeals most?",[("SAP (functional config)",["sap_functional"]),("SAP (ABAP/BTP development)",["sap_technical"]),("Salesforce",["salesforce_dev"]),("ServiceNow",["servicenow_dev"]),("Microsoft Dynamics / Oracle",["dynamics_consultant"]),("Process improvement, any tool",["process_excellence"])]),
 "security_eng":("Which security engineering focus appeals most?",[("Security tooling and detection",["security_eng"]),("Cloud security",["cloud_sec_eng"]),("Application/code security",["appsec_eng"]),("Identity and access",["iam_eng"]),("Securing CI/CD pipelines",["devsecops_eng"])]),
 "low_level":("Which low-level work appeals most?",[("OS, runtimes, databases internals",["systems_programmer"]),("Compilers and languages",["compiler_eng"]),("Profiling and speed",["perf_eng"]),("Scientific/HPC computing",["hpc_eng"])]),
 "enterprise_dev":("Which business domain appeals most?",[("Corporate systems (Java/.NET)",["enterprise_app_dev"]),("E-commerce platforms",["ecommerce_dev"]),("System integrations",["integration_eng"]),("Payments and fintech",["payments_eng"]),("Compliance/regtech",["regtech"]),("Mainframe core systems",["mainframe_dev"])]),
 "games":("Which game work appeals most?",[("Gameplay programming",["game_dev"]),("Rendering/engine",["graphics_eng"]),("Multiplayer backends",["game_server_dev"]),("AR/VR",["xr_dev"]),("Game design",["game_designer"]),("Technical art",["tech_artist"])]),
 "physical_sw":("Which physical-world software appeals most?",[("Devices and firmware",["embedded_eng"]),("Robots",["robotics_sw"]),("Vehicles and EVs",["automotive_sw"])]),
 "analytics":("Which analytics work appeals most?",[("General business questions",["data_analyst"]),("Dashboards and BI models",["bi_dev"]),("Product usage and A/B tests",["product_analyst"]),("Marketing and customers",["marketing_analytics"])]),
 "quant":("Which quantitative work appeals most?",[("Coding trading/risk systems",["quant_dev"]),("Financial modeling",["quant_analyst"]),("Optimization (logistics, scheduling)",["or_analyst"]),("Statistics and study design",["statistician"])]),
 "offense":("Which offensive security work appeals most?",[("Pentesting apps and networks",["pentester"]),("Full adversary emulation",["red_team"]),("Breaking AI systems",["ai_red_team"]),("Reverse-engineering malware",["malware_analyst"])]),
 "domain":("Which mission appeals most?",[("Healthcare",["health_informatics"]),("Biology/genomics",["bioinformatics"]),("Government services",["govtech_eng"]),("Education",["edtech_eng"]),("Climate and energy",["climate_tech"])]),
}
for c,(text,opts) in T.items():
    Q.append({"id":f"tb_{c}","type":"tiebreak","cluster":c,"text":text,
      "options":[{"label":l,"boost":ids} for l,ids in opts]+[{"label":"No preference","boost":[]},
                 {"label":"None of these appeal to me","boost":[],"penalize":[i for _,ids in opts for i in ids]}]})

# ---------------- QUALITY CHECK ----------------
data=json.load(open(str(HERE/"out/jobs.json"))); jobs=data["jobs"]; DIMS=data["trait_model"]["dimensions"]
sd={}
for k in DIMS:
    xs=[j["traits"][k] for j in jobs]; mu=sum(xs)/len(xs); sd[k]=math.sqrt(sum((x-mu)**2 for x in xs)/len(xs))
for q in Q:
    if q["type"] in ("likert","choice","forced"):
        for o in q["options"]:
            for d in o["effect"]: assert d in DIMS,(q["id"],d)
        # discrimination: how far apart the options pull each dim, scaled by how much jobs differ on it
        disc=0
        for d in q["dims"]:
            # options that don't mention a dim give no evidence on it -> treat as the neutral prior 0.5
            vals=[o["effect"].get(d,0.5) for o in q["options"]]
            disc+= (max(vals)-min(vals))*sd[d]
        q["discrimination"]=round(disc,3)
    if q["type"]=="tiebreak":
        for o in q["options"]:
            for i in o["boost"]: assert i in {j["id"] for j in jobs},i
ids=[q["id"] for q in Q]; assert len(ids)==len(set(ids))
scored=[q for q in Q if "discrimination" in q]
weak=[q for q in scored if q["discrimination"]<0.1]
cov={k:sum(1 for q in scored if k in q["dims"]) for k in DIMS}
json.dump({"version":"phase3","likert_values":LV,"questions":Q},open(str(HERE/"out/questions.json"),"w"),indent=1,ensure_ascii=False)
from collections import Counter
print(len(Q),"questions",Counter(q["type"] for q in Q))
print("weak (<0.1):",[(q["id"],q["discrimination"]) for q in weak])
print("coverage:",sorted(cov.items(),key=lambda x:x[1])[:8])
print("strongest:",[(q["id"],q["discrimination"]) for q in sorted(scored,key=lambda q:-q["discrimination"])[:8]])
