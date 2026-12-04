"""Phase 2: trait model. Scores every job 0..1 on each dimension.
Method: dimension defaults -> family baseline -> per-role overrides -> derived dims (RIASEC from code, lifestyle).
"""
HERE = __import__("pathlib").Path(__file__).resolve().parent
import json, math
from itertools import combinations

data = json.load(open(str(HERE/"out/jobs.json")))
jobs = data["jobs"]

DIMS = {
 # group, label, 0 means, 1 means
 "coding":      ("skills","Hands-on coding","rarely writes code","writes code most of the day"),
 "systems":     ("skills","Systems & infrastructure","no infra work","lives in servers, networks, cloud"),
 "data":        ("skills","Data & analytics","little data work","data is the core material"),
 "math":        ("skills","Math & theory","little math","heavy math, stats or theory"),
 "security":    ("skills","Security mindset","security is someone else's job","security is the job"),
 "design":      ("skills","Visual & UX design","no design","design is the core output"),
 "writing":     ("skills","Writing & explaining","little writing","writing/explaining is central"),
 "business":    ("skills","Business & domain","pure tech","business outcomes drive the work"),
 "ml":          ("skills","AI / ML","no AI/ML","AI/ML is the core"),
 "hardware":    ("skills","Hardware & physical","purely software","physical devices/sites"),
 "people":      ("style","People-facing time","mostly solo","most time with people"),
 "leadership":  ("style","Managing people","no reports","manages teams/managers"),
 "deep_focus":  ("style","Deep focus","constant interruptions","long uninterrupted focus"),
 "ambiguity":   ("style","Ambiguity & greenfield","well-defined tasks","undefined problems"),
 "on_call":     ("style","On-call / incident pressure","none","frequent pager/incidents"),
 "travel":      ("style","Client onsite / travel","none","frequent onsite or travel"),
 "routine":     ("style","Routine & process","varied work","repeatable, process-driven"),
 "pace":        ("style","Fast pace","steady pace","fast, shifting priorities"),
 "creativity":  ("style","Creative output","executes specs","invents new things"),
 "a_tf":        ("anchor","Technical/functional mastery (Schein)","",""),
 "a_gm":        ("anchor","General management (Schein)","",""),
 "a_au":        ("anchor","Autonomy/independence (Schein)","",""),
 "a_se":        ("anchor","Security/stability (Schein)","",""),
 "a_ec":        ("anchor","Entrepreneurial creativity (Schein)","",""),
 "a_sv":        ("anchor","Service/dedication to a cause (Schein)","",""),
 "a_ch":        ("anchor","Pure challenge (Schein)","",""),
 "a_ls":        ("anchor","Lifestyle integration (Schein)","",""),
 "v_recognition":("value","Recognition & advancement (O*NET)","",""),
 "v_relationships":("value","Relationships & service (O*NET)","",""),
 "R":("riasec","Realistic","",""),"I":("riasec","Investigative","",""),"A":("riasec","Artistic","",""),
 "S":("riasec","Social","",""),"E":("riasec","Enterprising","",""),"C":("riasec","Conventional","",""),
}

DEFAULT = dict(coding=.5,systems=.3,data=.3,math=.3,security=.2,design=.1,writing=.4,business=.3,ml=.1,hardware=.1,
  people=.3,leadership=.1,deep_focus=.6,ambiguity=.5,on_call=.2,travel=.1,routine=.4,pace=.5,creativity=.5,
  a_tf=.7,a_gm=.2,a_au=.5,a_se=.5,a_ec=.3,a_sv=.3,a_ch=.6,v_achievement=.6,v_recognition=.4,v_relationships=.4)

FAMILY = {
 "SWE":  dict(coding=.95,systems=.5,deep_focus=.8,creativity=.6,a_ch=.7,a_tf=.85,on_call=.35),
 "ARCH": dict(coding=.55,systems=.7,business=.55,people=.55,writing=.6,leadership=.35,ambiguity=.75,a_tf=.8,a_gm=.45,a_ch=.8,v_recognition=.6,deep_focus=.6),
 "INFRA":dict(coding=.55,systems=.95,on_call=.7,security=.45,routine=.5,deep_focus=.65,a_tf=.85,a_se=.6),
 "SEC":  dict(security=.95,systems=.65,coding=.45,on_call=.5,deep_focus=.75,a_ch=.8,a_tf=.85,a_sv=.5),
 "DATA": dict(data=.9,math=.6,coding=.55,business=.55,writing=.5,deep_focus=.8,a_tf=.8),
 "AI":   dict(ml=.95,data=.8,math=.75,coding=.8,ambiguity=.7,a_ch=.9,pace=.7,creativity=.7,a_tf=.85),
 "QA":   dict(coding=.55,routine=.6,deep_focus=.7,systems=.4,a_tf=.7,a_se=.65),
 "PROD": dict(design=.5,business=.7,people=.7,writing=.7,coding=.2,ambiguity=.75,creativity=.75,deep_focus=.5,v_relationships=.6),
 "MGMT": dict(leadership=.9,people=.85,business=.7,coding=.2,a_gm=.9,a_tf=.3,v_recognition=.75,deep_focus=.3,writing=.65,ambiguity=.6),
 "BIZ":  dict(business=.85,people=.65,writing=.65,coding=.3,data=.45,routine=.5,travel=.35,a_se=.65,v_relationships=.6),
 "CUST": dict(people=.9,business=.7,writing=.65,coding=.5,travel=.5,pace=.75,v_relationships=.7,v_recognition=.55,deep_focus=.35,a_sv=.55),
 "SUP":  dict(systems=.55,people=.7,routine=.75,on_call=.6,coding=.2,a_sv=.7,a_se=.7,ambiguity=.3,a_ch=.35,deep_focus=.35),
 "CONT": dict(writing=.95,people=.55,creativity=.7,coding=.4,a_sv=.6,a_au=.6),
 "RES":  dict(math=.85,deep_focus=.95,ambiguity=.85,a_ch=.95,coding=.6,writing=.7,a_tf=.9,a_au=.7,v_achievement=.9,pace=.35),
 "IND":  dict(a_au=1.0,a_ec=1.0,ambiguity=.95,business=.75,a_se=.05,people=.6,pace=.8,coding=.6,a_gm=.5),
 "DOM":  dict(a_sv=.75,business=.55,coding=.7,data=.5),
}

O = {  # per-role overrides
 "frontend_eng":dict(design=.5,creativity=.7,systems=.25),
 "fullstack_eng":dict(design=.35,systems=.55,pace=.65),
 "mobile_native":dict(design=.45,systems=.4,deep_focus=.85,hardware=.2),"mobile_cross":dict(design=.5,systems=.25,pace=.75,business=.45),
 "enterprise_app_dev":dict(business=.55,routine=.55,a_se=.75,pace=.35,creativity=.45),
 "ecommerce_dev":dict(business=.6,a_se=.65,routine=.5),
 "integration_eng":dict(systems=.7,business=.5,routine=.5),
 "payments_eng":dict(business=.6,security=.55,math=.4,on_call=.5),
 "embedded_eng":dict(hardware=.9,systems=.6,math=.5),
 "systems_programmer":dict(systems=.9,math=.6,deep_focus=.95,a_ch=.9),
 "compiler_eng":dict(systems=.8,math=.8,deep_focus=.95,a_ch=.95),
 "perf_eng":dict(systems=.85,math=.55,data=.5,a_ch=.85),
 "game_dev":dict(creativity=.85,design=.5,math=.55,pace=.7),
 "graphics_eng":dict(math=.9,creativity=.75,design=.4,a_ch=.9),
 "game_server_dev":dict(systems=.75,on_call=.55,creativity=.6),
 "xr_dev":dict(design=.55,creativity=.85,math=.6,hardware=.4,ambiguity=.7),
 "blockchain_eng":dict(security=.7,math=.6,ambiguity=.75,a_ec=.6,pace=.75),
 "lowcode_dev":dict(coding=.55,business=.65,people=.5,routine=.55,deep_focus=.55),
 "rpa_dev":dict(coding=.6,business=.6,routine=.6,creativity=.4),
 "mainframe_dev":dict(routine=.7,a_se=.85,pace=.25,creativity=.3,business=.5),
 "robotics_sw":dict(hardware=.8,math=.75,ml=.5,creativity=.7),
 "automotive_sw":dict(hardware=.7,math=.5,routine=.55,security=.4),
 "hpc_eng":dict(math=.85,systems=.75,data=.6,a_sv=.5),
 "search_eng":dict(data=.6,math=.6,ml=.5),
 "dev_tools_eng":dict(systems=.65,a_sv=.55,people=.4),
 "web_dev_cms":dict(design=.55,coding=.75,people=.45,deep_focus=.6,a_ch=.4,pace=.6),
 "tech_lead":dict(coding=.75,leadership=.55,people=.6,a_gm=.5),
 "staff_eng":dict(coding=.7,leadership=.3,a_tf=.95,a_ch=.9,writing=.7),
 "software_architect":dict(coding=.5,writing=.7),
 "solutions_architect":dict(coding=.35,people=.75,business=.7,travel=.35,writing=.7),
 "enterprise_architect":dict(coding=.15,business=.85,people=.7,a_gm=.6,writing=.8),
 "cloud_architect":dict(systems=.95,coding=.4,security=.5),
 "data_architect":dict(data=.9,coding=.4,systems=.6),
 "security_architect":dict(security=.95,coding=.3),
 "integration_architect":dict(coding=.4),
 "network_architect":dict(systems=.9,hardware=.5,coding=.25),
 "devops_eng":dict(coding=.7,pace=.65),
 "sre":dict(coding=.7,on_call=.9,data=.45),
 "platform_eng":dict(coding=.75,on_call=.55,a_sv=.5,creativity=.55),
 "cloud_eng":dict(coding=.5),
 "devsecops_eng":dict(security=.8,coding=.65),
 "mlops_eng":dict(systems=.8,coding=.8,ml=.75,math=.4),
 "network_eng":dict(hardware=.6,coding=.25,routine=.6),
 "sysadmin":dict(coding=.3,routine=.65,people=.4),
 "dba":dict(data=.6,coding=.4,routine=.6,on_call=.6),
 "finops":dict(systems=.6,business=.75,data=.7,coding=.3,on_call=.1,people=.6),
 "release_eng":dict(coding=.6,routine=.7,on_call=.45),
 "observability_eng":dict(data=.6,coding=.7),
 "noc_eng":dict(coding=.15,routine=.85,on_call=.9,a_ch=.35,deep_focus=.35,ambiguity=.25),
 "datacenter_eng":dict(hardware=.95,coding=.1,routine=.7,travel=.4,deep_focus=.4),
 "virtualization_eng":dict(coding=.3,routine=.6),
 "telecom_eng":dict(hardware=.7,coding=.25,travel=.35),
 "soc_analyst":dict(coding=.25,routine=.75,on_call=.8,a_ch=.55,deep_focus=.55),
 "security_eng":dict(coding=.65),
 "appsec_eng":dict(coding=.8,people=.45),
 "cloud_sec_eng":dict(systems=.85,coding=.6),
 "pentester":dict(coding=.6,creativity=.75,writing=.6,on_call=.15,a_ch=.95,travel=.25),
 "red_team":dict(coding=.7,creativity=.85,on_call=.2,a_ch=1.0),
 "threat_intel":dict(writing=.8,data=.6,coding=.35,on_call=.3),
 "dfir":dict(on_call=.85,writing=.65,pace=.75),
 "grc_analyst":dict(coding=.05,systems=.35,business=.7,writing=.8,routine=.7,people=.6,on_call=.1,a_se=.75),
 "iam_eng":dict(systems=.75,routine=.6),
 "vuln_mgmt":dict(routine=.7,coding=.3,data=.45),
 "malware_analyst":dict(coding=.75,systems=.8,deep_focus=.95,a_ch=.95,on_call=.3),
 "ot_security":dict(hardware=.75,travel=.4),
 "ai_red_team":dict(ml=.75,creativity=.85,coding=.6,writing=.6,a_ch=.95,on_call=.15,ambiguity=.8),
 "security_consultant":dict(people=.75,business=.65,travel=.45,coding=.3,writing=.75,on_call=.2),
 "data_analyst":dict(coding=.4,math=.45,people=.5,routine=.5),
 "bi_dev":dict(coding=.5,design=.35,routine=.55,math=.4),
 "data_eng":dict(coding=.85,systems=.7,math=.35,business=.35,on_call=.45),
 "analytics_eng":dict(coding=.75,math=.4,business=.5),
 "data_scientist":dict(math=.85,ml=.65,coding=.7,ambiguity=.7,a_ch=.8),
 "product_analyst":dict(business=.7,people=.6,coding=.45,math=.55),
 "marketing_analytics":dict(business=.8,people=.55,coding=.35,math=.5,creativity=.55),
 "data_governance":dict(coding=.15,business=.7,writing=.7,routine=.65,people=.6,math=.2),
 "mdm_specialist":dict(coding=.15,routine=.8,math=.15,a_se=.7,a_ch=.35),
 "db_developer":dict(coding=.8,systems=.5,math=.3),
 "or_analyst":dict(math=.95,coding=.6,business=.6,a_ch=.85),
 "statistician":dict(math=.95,coding=.55,writing=.65,a_sv=.5),
 "quant_dev":dict(math=.9,coding=.9,business=.6,pace=.8,on_call=.4,v_recognition=.6),
 "quant_analyst":dict(math=.95,coding=.7,business=.65,pace=.8,v_recognition=.6),
 "gis_analyst":dict(hardware=.2,design=.4,coding=.4,math=.5,routine=.55,a_sv=.5),
 "ai_engineer":dict(coding=.9,math=.45,ml=.85,pace=.85,people=.4),
 "ml_engineer":dict(coding=.85,math=.7),
 "applied_scientist":dict(math=.85,coding=.7,ambiguity=.8),
 "ai_researcher":dict(math=.95,coding=.7,ambiguity=.9,deep_focus=.95,writing=.75,pace=.6,v_achievement=.9),
 "cv_engineer":dict(math=.8),"nlp_engineer":dict(math=.75,writing=.5),
 "ai_trainer":dict(ml=.5,data=.5,math=.3,coding=.35,routine=.8,ambiguity=.3,a_ch=.4,a_au=.8,creativity=.3,a_tf=.5,deep_focus=.7,pace=.4),
 "ai_product_mgr":dict(coding=.3,math=.35,people=.8,business=.8,writing=.75,leadership=.3,a_gm=.6),
 "ai_consultant":dict(coding=.3,math=.3,people=.85,business=.85,writing=.8,travel=.45,a_gm=.5,v_relationships=.6),
 "ai_governance":dict(coding=.1,math=.25,data=.4,writing=.9,business=.75,people=.7,security=.6,routine=.55,a_sv=.65,a_ch=.6),
 "ai_transformation_lead":dict(coding=.15,math=.2,leadership=.75,people=.9,business=.9,a_gm=.85,a_tf=.4,writing=.75),
 "sdet":dict(coding=.75,routine=.5),
 "manual_qa":dict(coding=.1,routine=.85,a_ch=.35,ambiguity=.25,deep_focus=.6),
 "perf_tester":dict(coding=.65,systems=.7,data=.55),
 "qa_lead":dict(leadership=.65,people=.7,coding=.4,a_gm=.6),
 "ai_evals_eng":dict(ml=.75,data=.65,coding=.75,math=.55,ambiguity=.75,a_ch=.85,routine=.4),
 "accessibility_specialist":dict(design=.65,coding=.5,a_sv=.85,writing=.65,people=.55),
 "product_manager":dict(people=.85,leadership=.35,a_gm=.65),
 "technical_pm":dict(coding=.35,systems=.55,people=.8,a_gm=.6),
 "product_owner":dict(routine=.55,people=.8,ambiguity=.55),
 "ux_designer":dict(design=.9,people=.6,coding=.15),
 "ui_designer":dict(design=1.0,people=.4,business=.35,creativity=.9),
 "ux_researcher":dict(design=.5,data=.6,people=.85,writing=.8,math=.45),
 "content_designer":dict(design=.5,writing=1.0,people=.55),
 "design_technologist":dict(design=.8,coding=.75,creativity=.85,people=.5),
 "game_designer":dict(design=.75,creativity=.95,math=.45,business=.4),
 "tech_artist":dict(design=.85,creativity=.9,coding=.6,math=.55,business=.2),
 "eng_manager":dict(coding=.3),
 "head_of_eng":dict(leadership=1.0,coding=.1,business=.8),
 "cto":dict(leadership=.95,coding=.3,business=.85,ambiguity=.85,a_ec=.6),
 "cio_it_director":dict(leadership=.95,coding=.05,business=.85,routine=.5,a_se=.6,systems=.5),
 "head_of_data":dict(leadership=.9,data=.85,coding=.15,business=.85),
 "ciso":dict(leadership=.9,security=.95,coding=.05,on_call=.5),
 "it_project_mgr":dict(leadership=.6,coding=.05,routine=.65,a_se=.6,pace=.6),
 "program_mgr":dict(leadership=.6,coding=.15,systems=.45,ambiguity=.7),
 "scrum_master":dict(leadership=.4,coding=.05,routine=.6,a_sv=.6,v_relationships=.7,business=.45),
 "delivery_mgr":dict(leadership=.85,travel=.4,business=.8,coding=.1,pace=.7),
 "it_manager":dict(leadership=.8,systems=.6,coding=.1,on_call=.45,a_se=.65),
 "itsm_manager":dict(leadership=.75,routine=.8,coding=.05,systems=.5,on_call=.45,a_se=.7),
 "business_analyst":dict(coding=.1,data=.5,ambiguity=.6),
 "systems_analyst":dict(coding=.35,systems=.55),
 "tech_consultant":dict(travel=.55,ambiguity=.6,pace=.7,a_ch=.65),
 "sap_functional":dict(coding=.1,routine=.6,travel=.45),
 "sap_technical":dict(coding=.85,people=.4,business=.55,deep_focus=.7),
 "salesforce_dev":dict(coding=.75,people=.45,business=.6,deep_focus=.65),
 "servicenow_dev":dict(coding=.75,people=.45,business=.55,systems=.45,deep_focus=.65),
 "dynamics_consultant":dict(coding=.2,travel=.45),
 "digital_transformation":dict(coding=.1,leadership=.45,ambiguity=.8,travel=.55,a_gm=.6,a_ch=.7,creativity=.6),
 "it_auditor":dict(coding=.05,security=.65,routine=.75,travel=.4,a_se=.75,ambiguity=.3,writing=.75),
 "process_excellence":dict(coding=.25,data=.55,routine=.6),
 "sales_engineer":dict(coding=.45,v_recognition=.7,a_ec=.45),
 "fde":dict(coding=.85,ml=.65,ambiguity=.85,pace=.9,travel=.75,a_ch=.9,on_call=.4,deep_focus=.5),
 "tam":dict(coding=.25,systems=.5,on_call=.4,routine=.5),
 "customer_success_eng":dict(coding=.45,systems=.5,routine=.55),
 "gtm_engineer":dict(coding=.75,data=.65,people=.55,a_ec=.6,creativity=.65,travel=.1),
 "devrel":dict(coding=.75,writing=.9,people=.85,creativity=.8,travel=.5,a_sv=.6,v_recognition=.7,a_au=.65),
 "it_support":dict(hardware=.7,coding=.05,people=.85,on_call=.5),
 "tech_support_eng":dict(coding=.4,systems=.65,people=.7,a_ch=.5,ambiguity=.45),
 "app_support":dict(coding=.45,on_call=.75,business=.45),
 "m365_admin":dict(systems=.7,coding=.2,people=.55,on_call=.4),
 "tech_writer":dict(coding=.25,people=.45,routine=.55),
 "docs_engineer":dict(coding=.65,systems=.4),
 "tech_trainer":dict(people=.95,coding=.6,a_sv=.85,v_relationships=.8,travel=.35,writing=.8),
 "course_creator":dict(coding=.6,a_au=.95,a_ec=.85,creativity=.9,business=.65,a_se=.1,people=.5),
 "cs_researcher":dict(coding=.6),
 "research_engineer":dict(coding=.9,systems=.6,ml=.6,math=.75,pace=.55),
 "cs_lecturer":dict(people=.85,a_sv=.85,a_se=.75,coding=.45,v_relationships=.75,pace=.3,ambiguity=.6),
 "founder":dict(leadership=.8,people=.85,coding=.45,a_gm=.8,business=.95,on_call=.6,creativity=.85),
 "indie_saas":dict(coding=.9,leadership=.05,people=.35,design=.5,creativity=.85,deep_focus=.75,business=.7),
 "freelance_dev":dict(coding=.95,people=.55,a_ec=.6,deep_focus=.8,ambiguity=.6,a_se=.2,business=.5),
 "fractional_cto":dict(coding=.35,leadership=.65,people=.8,business=.85,a_gm=.75,systems=.7,deep_focus=.4),
 "jp_bilingual_dev":dict(coding=.8,people=.55,business=.55,travel=.3,routine=.5,a_se=.65,a_sv=.35,writing=.55,deep_focus=.65),
 "health_informatics":dict(coding=.4,routine=.55,people=.6,data=.6),
 "bioinformatics":dict(data=.85,math=.8,coding=.75,ml=.4,a_ch=.8),
 "govtech_eng":dict(a_se=.75,pace=.35,routine=.55),
 "edtech_eng":dict(design=.35,a_sv=.7),
 "climate_tech":dict(data=.55,hardware=.35,a_sv=.85),
 "regtech":dict(security=.55,routine=.6,business=.7,a_se=.7,a_sv=.4),
}

def riasec_scores(code):
    s = {k:.15 for k in "RIASEC"}
    for w,ch in zip((1.0,.75,.5),code): s[ch]=w
    return s

out=[]
for j in jobs:
    t = dict(DEFAULT); t.update(FAMILY[j["family_code"]]); t.update(O.get(j["id"],{}))
    m=j["market"]; r=m["remote_friendliness"]
    clamp=lambda x:min(1,max(0,x))
    t["a_ls"] = clamp(.3 + .5*r - .3*t["on_call"] - .2*t["travel"])
    rs = riasec_scores(j["riasec"]); t.update(rs)
    if j["track"]=="Indie": t["a_se"]=min(t["a_se"],.1); t["a_au"]=1.0
    else: t["a_au"] = clamp(.2 + .3*r + .3*t["ambiguity"] - .3*t["routine"] + .15*(j["track"]=="IC"))
    t["v_relationships"] = clamp(.1 + .45*t["people"] + .35*rs["S"])
    t["v_recognition"] = clamp(.5*t["v_recognition"] + .3*t["leadership"] + .2*rs["E"])
    t = {k:round(float(t[k]),2) for k in DIMS}
    j["traits"]=t
    # dealbreaker flags (hard filters the engine can apply)
    j["flags"]={
      "requires_people_mgmt": t["leadership"]>=.6,
      "requires_client_facing": j["track"]=="Client" or t["people"]>=.85,
      "heavy_on_call": t["on_call"]>=.7,
      "little_coding": t["coding"]<=.2,
      "heavy_coding": t["coding"]>=.8,
      "frequent_travel": t["travel"]>=.5,
      "variable_income": j["track"]=="Indie",
      "mostly_onsite": r<.45,
      "needs_years": j["min_years"],
    }
assert all(len(j["traits"])==len(DIMS) for j in jobs)

# Specialty clusters: roles whose work-style profiles are near-identical and differ mainly by
# subject matter. Phase 3 asks one tiebreaker question per cluster, only when 2+ members are in the running.
CLUSTERS = {
 "mobile":   ["mobile_native","mobile_cross"],
 "infra_ops":["sysadmin","virtualization_eng","m365_admin"],
 "ml_specialty":["ml_engineer","nlp_engineer","cv_engineer","applied_scientist","research_engineer"],
 "architecture":["software_architect","integration_architect","cloud_architect","data_architect","security_architect","network_architect"],
 "erp_crm":["sap_functional","dynamics_consultant","sap_technical","salesforce_dev","servicenow_dev","process_excellence"],
 "security_eng":["security_eng","cloud_sec_eng","appsec_eng","iam_eng","devsecops_eng"],
 "low_level":["systems_programmer","compiler_eng","perf_eng","hpc_eng"],
 "enterprise_dev":["enterprise_app_dev","ecommerce_dev","integration_eng","payments_eng","regtech","mainframe_dev"],
 "games":["game_dev","graphics_eng","game_server_dev","xr_dev","game_designer","tech_artist"],
 "physical_sw":["embedded_eng","robotics_sw","automotive_sw"],
 "analytics":["data_analyst","bi_dev","product_analyst","marketing_analytics"],
 "quant":["quant_dev","quant_analyst","or_analyst","statistician"],
 "offense":["pentester","red_team","ai_red_team","malware_analyst"],
 "domain":["health_informatics","bioinformatics","govtech_eng","edtech_eng","climate_tech"],
}
ids={j["id"] for j in jobs}
for c,ms in CLUSTERS.items():
    for m in ms: assert m in ids,(c,m)
for j in jobs: j["cluster"]=next((c for c,ms in CLUSTERS.items() if j["id"] in ms),None)
data["clusters"]=CLUSTERS

data["trait_model"]={"version":"phase2","dimensions":{k:{"group":v[0],"label":v[1],"low":v[2],"high":v[3]} for k,v in DIMS.items()},
  "method":"defaults -> job-family baseline -> per-role overrides (analyst rubric informed by O*NET, roadmap.sh, SFIA, job postings); RIASEC from O*NET-style Holland code (1st=1.0, 2nd=.75, 3rd=.5, others=.15); lifestyle anchor derived from remote score minus on-call and travel."}
json.dump(data,open(str(HERE/"out/jobs.json"),"w"),indent=1,ensure_ascii=False)

# ---------- checks ----------
K=list(DIMS)
def vec(j): return [j["traits"][k] for k in K]
def dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
V={j["id"]:vec(j) for j in jobs}
pairs=sorted(((dist(V[a["id"]],V[b["id"]]),a["id"],b["id"]) for a,b in combinations(jobs,2)))
print("closest pairs:"); [print(f"  {d:.3f} {a} ~ {b}") for d,a,b in pairs[:15]]
print("dimension spread (stdev):")
for k in K:
    xs=[j["traits"][k] for j in jobs]; mu=sum(xs)/len(xs); sd=math.sqrt(sum((x-mu)**2 for x in xs)/len(xs))
    print(f"  {k:16s} sd={sd:.2f}")
