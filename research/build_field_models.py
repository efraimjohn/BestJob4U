"""Fields v1: trait model + question bank for non-tech fields (Tourism & Hospitality, Agribusiness & Entrepreneurship).
Same engine and method as the tech field: defaults -> family baseline -> per-role overrides -> derived dims.
Outputs app/data/jobs_<field>.json and app/data/questions_<field>.json in the tech schema.
"""
HERE = __import__("pathlib").Path(__file__).resolve().parent
import json, math, re
from itertools import combinations

F = json.load(open(str(HERE/"out/fields_v1.json")))
roles = F["roles"]; SRC = F["sources"]

# ---------------- dimensions ----------------
DIMS = {
 "service":   ("skills","Guest & customer service"),
 "selling":   ("skills","Selling & persuading"),
 "numbers":   ("skills","Numbers & analysis"),
 "admin":     ("skills","Documents & procedures"),
 "physical":  ("skills","Physical & outdoor work"),
 "languages": ("skills","Foreign languages & cultures"),
 "creative":  ("skills","Creative & marketing work"),
 "technical": ("skills","Technical systems & tools"),
 "food":      ("skills","Food & beverage"),
 "agri":      ("skills","Crops, animals & farm science"),
 "people":    ("style","People-facing time"),
 "leadership":("style","Managing people"),
 "routine":   ("style","Routine & process"),
 "pace":      ("style","Fast pace"),
 "travel":    ("style","Field work & travel"),
 "shifts":    ("style","Shifts, nights & weekends"),
 "abroad":    ("style","Living and working abroad"),
 "ambiguity": ("style","Open-ended problems"),
 "a_tf":("anchor","Technical/functional mastery (Schein)"),"a_gm":("anchor","General management (Schein)"),
 "a_au":("anchor","Autonomy/independence (Schein)"),"a_se":("anchor","Security/stability (Schein)"),
 "a_ec":("anchor","Entrepreneurial creativity (Schein)"),"a_sv":("anchor","Service/dedication to a cause (Schein)"),
 "a_ch":("anchor","Pure challenge (Schein)"),"a_ls":("anchor","Lifestyle integration (Schein)"),
 "v_recognition":("value","Recognition & advancement (O*NET)"),"v_relationships":("value","Relationships & service (O*NET)"),
 "R":("riasec","Realistic"),"I":("riasec","Investigative"),"A":("riasec","Artistic"),
 "S":("riasec","Social"),"E":("riasec","Enterprising"),"C":("riasec","Conventional"),
}
FIELD_DIMS = {"tourism_hospitality":[d for d in DIMS if d!="agri"], "agribusiness":list(DIMS)}

DEFAULT = dict(service=.4,selling=.3,numbers=.3,admin=.4,physical=.3,languages=.2,creative=.3,technical=.3,food=.1,agri=.15,
  people=.6,leadership=.15,routine=.5,pace=.5,travel=.2,shifts=.35,abroad=0,ambiguity=.4,
  a_tf=.5,a_gm=.2,a_au=.4,a_se=.55,a_ec=.25,a_sv=.45,a_ch=.45,v_recognition=.4)

FAM = {
 # tourism & hospitality
 "T_SALES":dict(service=.7,selling=.7,admin=.5,languages=.4,people=.8,pace=.6,technical=.45,shifts=.3),
 "T_GUEST":dict(service=.9,people=.9,routine=.6,shifts=.75,pace=.6,languages=.4,a_sv=.6,a_tf=.4),
 "T_FNB":  dict(food=.9,service=.7,physical=.65,shifts=.8,pace=.8,people=.7,routine=.55),
 "T_OPS":  dict(technical=.7,numbers=.55,admin=.6,routine=.6,shifts=.8,people=.35,pace=.7,a_tf=.75,a_se=.65),
 "T_MGMT": dict(leadership=.85,people=.85,numbers=.55,service=.7,a_gm=.85,shifts=.55,pace=.7,v_recognition=.7,ambiguity=.55,a_tf=.35),
 "T_ANALYST":dict(numbers=.9,technical=.6,people=.3,routine=.5,shifts=.2,a_tf=.8,ambiguity=.5,service=.2),
 "T_MKT":  dict(creative=.8,selling=.55,people=.55,numbers=.4,shifts=.2,ambiguity=.6,service=.3),
 "T_GOV":  dict(admin=.75,people=.6,a_se=.9,a_sv=.8,routine=.65,pace=.35,shifts=.15,travel=.35,service=.5),
 "T_EVENTS":dict(creative=.7,people=.85,service=.7,pace=.8,shifts=.6,travel=.3,ambiguity=.6,selling=.5),
 "T_ABROAD":dict(service=.85,people=.85,physical=.6,shifts=.85,abroad=1,routine=.65,pace=.8,languages=.55,a_se=.5),
 "T_ENTRE":dict(a_ec=.95,a_au=.95,a_se=.05,selling=.7,ambiguity=.85,creative=.7,leadership=.5,numbers=.5,a_ch=.7),
 "T_DOCS": dict(admin=.9,routine=.7,people=.55,languages=.3,a_se=.7,shifts=.2,service=.5),
 "T_EDU":  dict(people=.85,a_sv=.85,creative=.5,admin=.5,shifts=.15,a_se=.7,pace=.4,service=.4),
 "T_WELL": dict(service=.85,physical=.7,people=.85,shifts=.6,a_sv=.6,routine=.6),
 # agribusiness & entrepreneurship
 "A_SALES":dict(selling=.9,people=.8,travel=.75,agri=.6,a_ec=.4,pace=.65,numbers=.45,physical=.4,service=.55),
 "A_FARM": dict(agri=.9,physical=.8,leadership=.55,routine=.55,technical=.55,shifts=.55,people=.5,a_tf=.65,ambiguity=.45),
 "A_ABROAD":dict(agri=.7,physical=.9,routine=.75,shifts=.6,abroad=1,people=.35,a_se=.55,a_tf=.4,pace=.6),
 "A_SUPPLY":dict(numbers=.7,admin=.65,people=.55,routine=.6,pace=.7,selling=.35,technical=.4,agri=.4,travel=.3),
 "A_PLANT":dict(technical=.7,routine=.7,physical=.55,food=.6,shifts=.7,leadership=.45,admin=.6,a_tf=.7,agri=.4),
 "A_FIN":  dict(numbers=.8,admin=.7,people=.7,travel=.55,agri=.4,routine=.6,a_se=.75,selling=.45),
 "A_GOV":  dict(admin=.75,people=.75,agri=.55,travel=.55,a_se=.9,a_sv=.85,routine=.6,pace=.35,shifts=.15),
 "A_DEV":  dict(people=.85,a_sv=.9,agri=.55,travel=.7,admin=.6,ambiguity=.55,creative=.45,leadership=.4,a_se=.4),
 "A_ENTRE":dict(a_ec=.95,a_au=.95,a_se=.05,selling=.75,ambiguity=.85,creative=.6,leadership=.5,numbers=.55,agri=.6,a_ch=.7),
 "A_ANALYST":dict(numbers=.85,technical=.5,admin=.5,people=.35,a_tf=.75,agri=.45,ambiguity=.55,shifts=.1),
 "A_MGMT": dict(leadership=.85,numbers=.6,people=.8,a_gm=.85,agri=.6,pace=.7,v_recognition=.7,selling=.5,a_tf=.35),
}

# id: (family, RIASEC code, overrides, cluster)
R = {
 # ---- Tourism & Hospitality ----
 "travel_consultant":("T_SALES","ECS",{},"travel_sales"),
 "travel_sales_global":("T_SALES","ECS",{"languages":.55,"shifts":.55},"travel_sales"),
 "remote_travel_sales":("T_SALES","ECS",{"shifts":.6,"a_au":.6,"a_ls":.7},"travel_sales"),
 "corporate_travel":("T_SALES","CES",{"admin":.7,"selling":.35,"routine":.65},"travel_sales"),
 "tour_coordinator":("T_EVENTS","ESC",{"travel":.6,"creative":.45,"admin":.55,"physical":.45},"tours"),
 "tour_guide":("T_EVENTS","SEA",{"travel":.8,"physical":.65,"languages":.6,"creative":.5,"service":.8,"a_au":.6},"tours"),
 "cabin_crew":("T_GUEST","SER",{"travel":.9,"physical":.6,"shifts":.9,"languages":.5,"v_recognition":.6,"a_ls":.2},"aviation_front"),
 "ground_staff":("T_GUEST","SCE",{"shifts":.9,"admin":.55,"technical":.45},"aviation_front"),
 "airline_reservations":("T_SALES","CSE",{"selling":.4,"technical":.6,"routine":.75,"shifts":.6},"travel_sales"),
 "ota_support":("T_GUEST","SCE",{"shifts":.85,"technical":.5,"routine":.75,"people":.75},"travel_sales"),
 "events_coordinator":("T_EVENTS","ESA",{},"events"),
 "events_entrepreneur":("T_ENTRE","EAS",{"creative":.8,"people":.85,"shifts":.6,"service":.6},"events"),
 "tourism_officer":("T_GOV","SEC",{"creative":.45},"gov_tourism"),
 "destination_marketing":("T_MKT","AEC",{},None),
 "front_office":("T_GUEST","SCE",{"admin":.55},"hotel_front"),
 "guest_relations":("T_GUEST","SEA",{"service":.95,"languages":.55},"hotel_front"),
 "hotel_sales":("T_SALES","ESC",{"selling":.85,"travel":.35,"shifts":.2,"v_recognition":.6},"hotel_sales"),
 "revenue_reservations":("T_ANALYST","CIE",{},"revenue"),
 "fnb_supervisor":("T_FNB","ESR",{"leadership":.55,"food":.7},"fnb"),
 "culinary":("T_FNB","RAE",{"creative":.65,"people":.35,"service":.3,"a_tf":.75},None),
 "housekeeping_sup":("T_GUEST","RCS",{"physical":.75,"leadership":.6,"routine":.75,"people":.55,"service":.6},None),
 "hotel_manager":("T_MGMT","ESC",{},"hotel_mgmt"),
 "cruise_guest_services":("T_ABROAD","SCE",{"admin":.55,"physical":.35},"cruise"),
 "japan_ssw_hotel":("T_ABROAD","SCR",{"languages":.85,"routine":.75},"abroad_hotel"),
 "hospitality_instructor":("T_EDU","SEA",{},None),
 "tourism_entrepreneur":("T_ENTRE","ESA",{"service":.6,"travel":.5,"physical":.5},None),
 "ecotourism_officer":("T_GOV","SRI",{"physical":.6,"travel":.6,"a_sv":.9,"agri":.3},"gov_tourism"),
 "casino_host":("T_SALES","ESC",{"service":.85,"selling":.8,"shifts":.85,"languages":.6,"v_recognition":.6},"hotel_sales"),
 "concierge":("T_GUEST","SEC",{"languages":.55,"creative":.35},"hotel_front"),
 "duty_manager":("T_MGMT","ESC",{"leadership":.65,"shifts":.85,"a_gm":.6,"service":.8},"hotel_mgmt"),
 "fnb_manager":("T_MGMT","ESR",{"food":.75,"physical":.45},"fnb"),
 "mice_sales":("T_SALES","ESA",{"selling":.85,"creative":.55,"travel":.4,"shifts":.3,"v_recognition":.65},"hotel_sales"),
 "flight_dispatcher":("T_OPS","ICR",{"technical":.85,"numbers":.7,"a_ch":.6},"aviation_ops"),
 "crew_scheduler":("T_OPS","CEI",{"people":.45,"pace":.75},"aviation_ops"),
 "ramp_agent":("T_OPS","RCS",{"physical":.9,"technical":.55,"numbers":.3,"admin":.4,"a_tf":.5,"pace":.8},"aviation_ops"),
 "air_cargo":("T_OPS","CRE",{"physical":.5,"admin":.75},"aviation_ops"),
 "airline_revenue":("T_ANALYST","CIE",{"numbers":.95,"pace":.6},"revenue"),
 "airline_sales_wfh":("T_SALES","ECS",{"technical":.55,"a_ls":.7,"shifts":.55},"travel_sales"),
 "crewing_docs":("T_DOCS","CSE",{},"docs"),
 "visa_consultant":("T_DOCS","CSE",{"people":.7,"selling":.35,"service":.65},"docs"),
 "ota_partner":("T_SALES","EIC",{"numbers":.7,"selling":.75,"technical":.55,"service":.45,"v_recognition":.6,"shifts":.15},"hotel_sales"),
 "spa_therapist":("T_WELL","SRA",{},"wellness"),
 "spa_manager":("T_MGMT","ESR",{"physical":.3,"service":.8},"wellness"),
 "attractions_ops":("T_GUEST","RES",{"physical":.6,"leadership":.55,"technical":.45},None),
 "banquet_manager":("T_MGMT","ESR",{"food":.7,"creative":.5},"fnb"),
 "tour_product":("T_MKT","ECA",{"numbers":.55,"selling":.6,"travel":.3},"tours"),
 "japan_ssw_aviation":("T_ABROAD","RCS",{"physical":.85,"service":.5,"technical":.5,"languages":.8},"abroad_hotel"),
 "cruise_waiter":("T_ABROAD","SER",{"food":.75},"cruise"),
 "cruise_steward":("T_ABROAD","RSC",{"physical":.85,"people":.6,"routine":.8},"cruise"),
 "cruise_casino":("T_ABROAD","ECS",{"numbers":.6,"selling":.4},"cruise"),
 "cruise_shore":("T_ABROAD","ESA",{"selling":.55,"travel":.6,"creative":.45},"cruise"),
 "canada_fss":("T_ABROAD","ESR",{"food":.8,"leadership":.55,"a_se":.75},"abroad_hotel"),
 "gulf_hotel":("T_ABROAD","SEC",{"food":.4},"abroad_hotel"),
 "macau_resort":("T_ABROAD","SEC",{"food":.4},"abroad_hotel"),
 # ---- Agribusiness & Entrepreneurship ----
 "agri_sales_rep":("A_SALES","ESR",{},"field_sales"),
 "sales_agronomist":("A_SALES","ERI",{"agri":.8,"physical":.55,"technical":.5},"field_sales"),
 "agri_bd_manager":("A_MGMT","ECS",{"selling":.8,"travel":.5},None),
 "farm_supervisor":("A_FARM","REC",{},"farm_ops"),
 "farm_ops_manager":("A_MGMT","ERC",{"physical":.55,"technical":.55,"agri":.85},"farm_ops"),
 "commodity_buyer":("A_SUPPLY","ECS",{"selling":.6,"numbers":.75},"trading"),
 "agri_supply_chain":("A_SUPPLY","CER",{},"supply"),
 "food_qa":("A_PLANT","CIR",{"technical":.75,"leadership":.2,"food":.75},"plant"),
 "agri_loan_officer":("A_FIN","CES",{},"finance"),
 "dti_development":("A_GOV","ESC",{"agri":.35,"selling":.4,"creative":.4},"gov"),
 "coop_officer":("A_DEV","SEC",{"leadership":.55,"a_se":.6},"gov"),
 "da_marketing":("A_GOV","ESC",{"selling":.45},"gov"),
 "agri_project_officer":("A_DEV","SEI",{},"dev"),
 "agri_insurance":("A_FIN","CIR",{"travel":.65,"physical":.4,"selling":.25},"finance"),
 "export_trade":("A_SUPPLY","CEI",{"languages":.45,"admin":.8},"trading"),
 "agri_entrepreneur":("A_ENTRE","ERS",{"physical":.55},"entre"),
 "agri_ecommerce":("A_ENTRE","EAC",{"creative":.8,"technical":.5,"a_ls":.6,"physical":.2},"entre"),
 "msme_consultant":("A_ENTRE","ECS",{"numbers":.75,"admin":.7,"agri":.25,"people":.75,"a_ec":.6,"a_se":.25},"entre"),
 "biz_dev_franchise":("A_SALES","ECS",{"agri":.2,"travel":.6,"physical":.2},None),
 "store_manager_trainee":("A_MGMT","ESC",{"service":.7,"agri":.25,"routine":.6,"shifts":.6},"retail"),
 "livelihood_officer":("A_DEV","SEA",{},"dev"),
 "value_chain_analyst":("A_ANALYST","ICE",{},None),
 "japan_ssw_agri":("A_ABROAD","RCS",{"languages":.75},"abroad_farm"),
 "dar_arpo":("A_GOV","SEC",{"agri":.6},"gov"),
 "feedmill_sup":("A_PLANT","RCE",{"leadership":.6},"plant"),
 "agrivet_store":("A_MGMT","ESC",{"agri":.65,"service":.7,"leadership":.5,"a_gm":.5,"routine":.6},"retail"),
 "nz_dairy":("A_ABROAD","RCS",{"agri":.85,"shifts":.7},"abroad_farm"),
 "nz_herd_manager":("A_ABROAD","REI",{"agri":.9,"leadership":.6,"a_gm":.5,"technical":.55,"ambiguity":.45},"abroad_farm"),
 "au_farm":("A_ABROAD","RCS",{},"abroad_farm"),
 "au_meat":("A_ABROAD","RCS",{"agri":.4,"food":.6,"routine":.85},"abroad_farm"),
 "canada_farm":("A_ABROAD","RCS",{"agri":.75},"abroad_farm"),
 "korea_eps_agri":("A_ABROAD","RCS",{"languages":.6},"abroad_farm"),
 "japan_ssw_foodmfg":("A_ABROAD","RCS",{"agri":.3,"food":.75,"routine":.85,"languages":.7},"abroad_farm"),
 "contract_growing":("A_FARM","REI",{"travel":.65,"people":.65,"admin":.5},"farm_ops"),
 "cold_chain":("A_PLANT","CRE",{"food":.45,"leadership":.55,"agri":.25},"supply"),
 "scm_supervisor":("A_SUPPLY","CEI",{"leadership":.55,"numbers":.8},"supply"),
 "produce_buyer":("A_SUPPLY","ECR",{"selling":.5,"food":.55,"shifts":.55},"trading"),
 "dev_bank_lending":("A_FIN","CES",{"a_se":.85},"finance"),
 "agritech_ops":("A_DEV","ERS",{"technical":.55,"ambiguity":.75,"a_se":.3,"pace":.75,"a_sv":.75},"agritech"),
 "agritech_bd":("A_SALES","ECI",{"technical":.55,"ambiguity":.7,"a_se":.3,"agri":.45},"agritech"),
 "origination":("A_SUPPLY","ECS",{"selling":.65,"numbers":.8,"travel":.55},"trading"),
 "animal_health_sales":("A_SALES","EIS",{"agri":.8,"technical":.5},"field_sales"),
 "specialty_crop":("A_PLANT","REI",{"agri":.75,"food":.65,"creative":.4,"travel":.4},"plant"),
 "fiber_coco_officer":("A_GOV","SRI",{"agri":.8,"physical":.5,"travel":.65},"gov"),
 "area_sales_mgr":("A_SALES","ECS",{"leadership":.6,"a_gm":.6,"v_recognition":.65},"field_sales"),
 "agri_regulatory":("A_ANALYST","CIE",{"admin":.9,"routine":.7,"numbers":.5},None),
}

DEMAND_RANK = {"hot":4,"growing":3,"stable":2,"cooling":1}
# Approx. Nov 2026 rates (PHP per unit) for converting abroad pay; hours/month 173.
FX = {"USD":58,"JPY":0.375,"NZD":33,"AUD":37.5,"CAD":41.5,"AED":15.8,"KRW":0.0402,"MOP":7.2}
ABROAD_PHP = {  # monthly PHP range (converted), destination tag
 "cruise_guest_services":((1700*FX["USD"],3250*FX["USD"]),"Cruise ship"),
 "japan_ssw_hotel":((180e3*FX["JPY"],230e3*FX["JPY"]),"Japan"),
 "japan_ssw_agri":((170e3*FX["JPY"],220e3*FX["JPY"]),"Japan"),
 "japan_ssw_aviation":((185e3*FX["JPY"],202.5e3*FX["JPY"]),"Japan"),
 "japan_ssw_foodmfg":((180e3*FX["JPY"],260e3*FX["JPY"]),"Japan"),
 "cruise_waiter":((1500*FX["USD"],4000*FX["USD"]),"Cruise ship"),
 "cruise_steward":((1800*FX["USD"],4000*FX["USD"]),"Cruise ship"),
 "cruise_casino":((1200*FX["USD"],2500*FX["USD"]),"Cruise ship"),
 "cruise_shore":((1500*FX["USD"],2500*FX["USD"]),"Cruise ship"),
 "canada_fss":((17*173*FX["CAD"],25*173*FX["CAD"]),"Canada"),
 "gulf_hotel":((1800*FX["AED"],5500*FX["AED"]),"Middle East"),
 "macau_resort":((10000*FX["MOP"],18000*FX["MOP"]),"Macau"),
 "nz_dairy":((63000/12*FX["NZD"],76000/12*FX["NZD"]),"New Zealand"),
 "nz_herd_manager":((73000/12*FX["NZD"],90000/12*FX["NZD"]),"New Zealand"),
 "au_farm":((27*173*FX["AUD"],34*173*FX["AUD"]),"Australia"),
 "au_meat":((28*173*FX["AUD"],32*173*FX["AUD"]),"Australia"),
 "canada_farm":((16*173*FX["CAD"],19.42*173*FX["CAD"]),"Canada"),
 "korea_eps_agri":((10320*209*FX["KRW"],10320*260*FX["KRW"]),"Korea"),
}
ABROAD_DISCOUNT = 0.6   # rough savings-adjusted value of gross abroad pay (cost of living, deductions), used only for ranking
LANG = {"japan_ssw_hotel":{"ja":2},"japan_ssw_agri":{"ja":2},"japan_ssw_aviation":{"ja":2},"japan_ssw_foodmfg":{"ja":2}}
TRACK = {"IC":"Individual contributor","Mgmt":"Management","Client":"Client-facing","Indie":"Independent"}
GOV_IDS = {"tourism_officer","ecotourism_officer","dti_development","da_marketing","dar_arpo","fiber_coco_officer","coop_officer","hospitality_instructor"}

def riasec_scores(code):
    s={k:.15 for k in "RIASEC"}
    for w,ch in zip((1.0,.75,.5),code): s[ch]=w
    return s
clamp=lambda x:min(1,max(0,x))

def build(field):
    dims = FIELD_DIMS[field]
    jobs=[]
    for r in [x for x in roles if x["field"]==field]:
        fam,code,ov,cl = R[r["id"]]
        t=dict(DEFAULT); t.update(FAM[fam]); t.update(ov)
        m=r["market"]; rem=m["remote_friendliness"]
        abroad = r["id"] in ABROAD_PHP
        if abroad: t["abroad"]=1.0
        t.update(riasec_scores(code))
        if r["track"]=="Indie": t["a_se"]=min(t["a_se"],.1); t["a_au"]=1.0
        else: t["a_au"]=clamp(t.get("a_au",.4)*.5+.2+.3*rem+.2*t["ambiguity"]-.2*t["routine"])
        t["a_ls"]=clamp(t.get("a_ls",0) or (.35+.4*rem-.35*t["shifts"]-.15*t["travel"]-.25*t["abroad"]+.1))
        t["v_relationships"]=clamp(.1+.45*t["people"]+.35*t["S"])
        t["v_recognition"]=clamp(.5*t["v_recognition"]+.3*t["leadership"]+.2*t["E"])
        traits={k:round(float(t[k]),2) for k in dims}
        if abroad:
            (lo,hi),dest = ABROAD_PHP[r["id"]]; rng=[int(round(lo,-3)),int(round(hi,-3))]
        else:
            rng=m["ph_monthly_php"]; dest=None
        mid=(rng[0]+rng[1])/2
        req=(r["requirements"] or "")+" "+(m["abroad"] or "")
        tags=["Abroad" if abroad else "Philippines"]
        if dest: tags.append(dest)
        if m["abroad"] and not abroad: tags.append("Abroad route too")
        tags.append(TRACK[r["track"]])
        if r["id"] in GOV_IDS: tags.append("Government")
        if m["bicol_presence"]=="high" and not abroad: tags.append("Bicol / provinces")
        if rem>=.5: tags.append("Remote-friendly")
        tags.append({"hot":"Hot","growing":"Growing","stable":"Stable","cooling":"Cooling"}[m["demand"]])
        jobs.append({"id":r["id"],"title":r["title"],"family":fam,"summary":r["summary"],"riasec":code,"track":r["track"],
          "min_years":r["min_years"],"requirements":r["requirements"],
          "market":{"ph_senior_monthly_php":rng,"pay_basis":"converted from abroad pay (approx.)" if abroad else "PH monthly, entry → experienced",
             "pay_mid_php":mid*(ABROAD_DISCOUNT if abroad else 1),"abroad_pay":m["abroad"],"pay_confidence":m["pay_confidence"],
             "demand":m["demand"],"demand_rank":DEMAND_RANK[m["demand"]],"remote_friendliness":rem,
             "ph_market_presence":m["ph_market_presence"],"bicol_presence":m["bicol_presence"],"abroad_only":abroad,"destination":dest},
          "tags":tags,"lang_req":LANG.get(r["id"],{}),"traits":traits,"cluster":cl,"sources":r["sources"],
          "flags":{"requires_people_mgmt":traits["leadership"]>=.6,"sales_targets":traits["selling"]>=.7,
             "customer_facing_all_day":traits["service"]>=.85 or traits["people"]>=.9,"shift_work":traits["shifts"]>=.7,
             "physical_work":traits["physical"]>=.7,"frequent_travel":traits["travel"]>=.6,"variable_income":r["track"]=="Indie",
             "works_abroad":abroad,"needs_exam":bool(re.search(r"eligib|licen|test|TOPIK|NC II|accreditation|exam",req,re.I)),
             "needs_years":r["min_years"]}})
    clusters={}
    for j in jobs:
        if j["cluster"]: clusters.setdefault(j["cluster"],[]).append(j["id"])
    for c in [c for c,ms in clusters.items() if len(ms)<2]:
        for j in jobs:
            if j["cluster"]==c: j["cluster"]=None
        del clusters[c]
    fname=F["fields"][field]["name"]
    data={"version":"fields-v1-2026-11-27","kind":"field","field":field,"field_name":fname,
      "aliases":F["fields"][field]["aliases"],"isced":F["fields"][field]["isced"],
      "sources":{k:SRC[k] for k in sorted({s for j in jobs for s in j["sources"]})},
      "jobs":jobs,"clusters":clusters,
      "fx":{"rates_php":FX,"note":"Approximate Nov 2026 rates; abroad pay is gross and counted at 60% when ranking to reflect living costs."},
      "trait_model":{"version":"fields-v1","dimensions":{k:{"group":DIMS[k][0],"label":DIMS[k][1]} for k in dims},
        "method":"defaults -> job-family baseline -> per-role overrides; RIASEC from Holland code (1st=1.0, 2nd=.75, 3rd=.5); lifestyle, autonomy, relationships and recognition derived."},
      "ui":{"filter_groups":{"Location":["Philippines","Abroad"],
              "Destination":sorted({j["market"]["destination"] for j in jobs if j["market"]["destination"]}),
              "Track":["Individual contributor","Management","Client-facing","Independent"],
              "Other":["Government","Bicol / provinces","Remote-friendly"],"Demand":["Hot","Growing","Stable"]},
            "pay_label":"pay/mo","market_names":{"PH":"the Philippines","Global":"abroad","Both":"the Philippines and abroad"}}}
    return data, dims

# ---------------- questions ----------------
LIKERT=["Strongly disagree","Disagree","Neutral","Agree","Strongly agree"]; LV=[0.05,0.28,0.5,0.72,0.95]
def bank(field, dims):
    Q=[]; tour = field=="tourism_hospitality"
    def ok(eff): return {d:v for d,v in eff.items() if d in dims}
    def L(id,text,keyed,pair=None,w=1.0,gate=None):
        keyed={d:s for d,s in keyed.items() if d in dims}
        if not keyed: return
        opts=[{"label":lab,"effect":{d:(LV[i] if s>0 else 1-LV[i]) for d,s in keyed.items()},"weight":w*(0.4 if i==2 else 1.0)} for i,lab in enumerate(LIKERT)]
        Q.append({"id":id,"type":"likert","text":text,"dims":list(keyed),"keyed":keyed,"options":opts,"gate":gate,"pair":pair})
    def C(id,text,options,typ="choice",w=1.0,gate=None):
        options=[(l,ok(e)) for l,e in options if ok(e)]
        Q.append({"id":id,"type":typ,"text":text,"dims":sorted({d for _,e in options for d in e}),
                  "options":[{"label":l,"effect":e,"weight":w} for l,e in options],"gate":gate})
    def Fc(id,a,b):
        (la,da),(lb,db)=a,b
        C(id,"If you could only keep one, which matters more?",[(la,{da:.9,db:.3}),("Both equally",{da:.6,db:.6}),(lb,{db:.9,da:.3})],typ="forced",w=1.2)
    G=lambda d,op,v:{"dim":d,"op":op,"v":v}
    # context
    Q.append({"id":"ctx_years","type":"context","key":"years","text":"How many years of work experience do you have (any job after school)?",
      "options":[{"label":"None yet / fresh grad","value":0},{"label":"1–2","value":1.5},{"label":"3–5","value":4},{"label":"6–9","value":7},{"label":"10+","value":12}]})
    Q.append({"id":"ctx_market","type":"context","key":"market","text":"Where do you want to work?",
      "options":[{"label":"Philippines only","value":"PH"},{"label":"Open to both","value":"Both"},{"label":"Abroad is the goal","value":"Global"}]})
    Q.append({"id":"ctx_pivot","type":"context","key":"pivot","text":"How far from your course are you willing to go?",
      "options":[{"label":"Stay close to what I studied","value":0.2},{"label":"Some new skills are fine","value":0.5},{"label":"Open to a big change","value":0.9}]})
    Q.append({"id":"ctx_ja","type":"context","key":"ja","text":"Do you speak Japanese? Japan's skilled-worker visa needs about JLPT N4.",
      "options":[{"label":"No","value":0},{"label":"Learning (N5 level)","value":1},{"label":"About N4","value":2},{"label":"N3 or higher","value":3.5}]})
    for key,text in [("pay","High pay"),("demand","Strong demand for the role"),("remote","Work-from-home options"),
                     ("ph_presence","Lots of openings near home"),("stability","A steady, secure job (regular or government)")]:
        Q.append({"id":f"pri_{key}","type":"priority","key":key,"text":f"How important is this to you: {text}?",
          "options":[{"label":"Not important","value":0},{"label":"Somewhat","value":1},{"label":"Important","value":2},{"label":"Critical","value":3}]})
    for flag,text in [("requires_people_mgmt","managing a team"),("sales_targets","having sales targets"),
                      ("customer_facing_all_day","serving customers or guests all day"),("shift_work","night, weekend or holiday shifts"),
                      ("physical_work","physically demanding work"),("frequent_travel","frequent field work or travel"),
                      ("works_abroad","living abroad, away from family"),("variable_income","irregular income (own business, commission)")]:
        Q.append({"id":f"db_{flag}","type":"dealbreaker","flag":flag,"text":f"How do you feel about {text}?",
          "options":[{"label":"Hard no","value":"exclude"},{"label":"Prefer not","value":"penalize"},{"label":"Fine with it","value":"ok"},{"label":"I'd like that","value":"bonus"}]})
    # ---- skills ----
    if tour:
        L("srv1","I genuinely enjoy making guests or customers feel welcome and looked after.",{"service":1,"S":1},pair="srv2")
        L("srv2","Handling demanding or upset customers wears me out fast.",{"service":-1},pair="srv1")
        C("srv3","A guest is angry because their booking was lost. What do you do?",
          [("Calm them and fix it myself, right there",{"service":.95,"people":.9}),("Find the right person and hand it over",{"service":.5,"routine":.6}),
           ("Check the system to see what went wrong",{"technical":.75,"numbers":.5,"service":.4}),("Offer an upgrade to win them back",{"selling":.7,"service":.75})])
    else:
        L("srv1","I enjoy helping customers find the right product for their needs.",{"service":1,"S":1},pair="srv2")
        L("srv2","Dealing with customers all day would drain me.",{"service":-1,"people":-1},pair="srv1")
        C("srv3","A farmer says your product didn't work. What do you do?",
          [("Visit the farm and figure it out with them",{"service":.85,"agri":.8,"travel":.7}),("Replace it and keep the customer happy",{"service":.8,"selling":.6}),
           ("Check records and test results first",{"numbers":.6,"technical":.7,"admin":.6}),("Pass it to the technical team",{"service":.35,"routine":.6})])
    L("sel1","I like convincing people and closing a deal.",{"selling":1,"E":1},pair="sel2")
    L("sel2","Working toward monthly sales quotas sounds stressful to me.",{"selling":-1},pair="sel1")
    C("sel3","How would you like your pay to work?",[("Fixed salary only",{"selling":.1,"a_se":.85}),("Salary plus a small bonus",{"selling":.4,"a_se":.6}),
        ("Base plus big commissions",{"selling":.9,"a_ec":.6}),("Whatever my own business earns",{"a_ec":.95,"a_au":.9,"a_se":.1})],w=1.2)
    L("num1","I enjoy working with numbers: prices, budgets, data in spreadsheets.",{"numbers":1,"C":1},pair="num2")
    L("num2","Spreadsheets and math are my least favorite part of any job.",{"numbers":-1},pair="num1")
    L("num3","I'd enjoy figuring out the best price for something based on demand.",{"numbers":1,"I":1},gate=G("numbers",">",.45))
    L("adm1","I'm careful with paperwork: forms, permits and requirements have to be exactly right.",{"admin":1,"C":1},pair="adm2")
    L("adm2","Detailed documents and procedures bore me.",{"admin":-1,"routine":-1},pair="adm1")
    L("phy1","I'd rather be on my feet and moving than sit at a desk all day.",{"physical":1,"R":1},pair="phy2")
    L("phy2","I want an office or desk job, out of the sun and rain.",{"physical":-1},pair="phy1")
    C("phy3","Where would you like to spend most of your workday?",
      ([("At a desk or counter",{"physical":.1,"travel":.1}),("Walking around a hotel, airport or venue",{"physical":.55,"people":.8}),
        ("On a ship or plane",{"physical":.6,"travel":.9,"abroad":.6}),("Outdoors: tours, parks, beaches",{"physical":.8,"travel":.7})] if tour else
       [("At a desk in an office",{"physical":.1,"agri":.25}),("In a plant, warehouse or store",{"physical":.6,"technical":.55}),
        ("Driving around to farms and clients",{"travel":.9,"selling":.6,"agri":.6}),("Out on the farm itself",{"physical":.9,"agri":.95})]),w=1.3)
    L("lng1","I enjoy speaking other languages and getting to know other cultures.",{"languages":1},pair="lng2")
    L("lng2","I'd rather work in Filipino or English only.",{"languages":-1},pair="lng1")
    L("lng3","I'd study a new language (Japanese, Korean, Arabic...) for a job abroad.",{"languages":1,"abroad":1})
    L("cre1","I like creating things: promos, social posts, designs or event ideas.",{"creative":1,"A":1},pair="cre2")
    L("cre2","I'd rather follow a proven plan than come up with new ideas.",{"creative":-1,"routine":1},pair="cre1")
    L("tec1","I pick up booking systems, apps and machines quickly and like figuring them out." if tour else
      "I like figuring out machines, equipment, lab tests or farm technology.",{"technical":1,"I":1},pair="tec2")
    L("tec2","Technical systems and manuals make me nervous.",{"technical":-1},pair="tec1")
    if tour: L("tec3","Planning a flight (routes, weather, fuel, weight) sounds interesting to me.",{"technical":1,"numbers":1,"I":1},gate=G("technical",">",.4))
    L("food1","I enjoy cooking or working with food and drinks.",{"food":1,"R":1},pair="food2")
    L("food2","I'd rather not work in a kitchen or food plant.",{"food":-1},pair="food1")
    if not tour:
        L("agr1","I'm interested in how crops grow and how animals are raised.",{"agri":1,"I":1},pair="agr2")
        L("agr2","I'd like an agri job that keeps me away from the farm itself.",{"agri":-1,"physical":-1},pair="agr1")
        C("agr3","Which part of the farm-to-table chain interests you most?",
          [("Growing: crops, animals, the farm",{"agri":.95,"physical":.8,"R":.85}),("Processing: turning harvests into products",{"technical":.75,"food":.75,"routine":.65}),
           ("Moving and buying: logistics, trading",{"numbers":.75,"admin":.6,"agri":.4}),("Selling: products to farmers or buyers",{"selling":.9,"people":.8}),
           ("Supporting farmers: loans, programs, co-ops",{"a_sv":.85,"people":.8,"admin":.6}),("Starting my own agri business",{"a_ec":.95,"a_au":.9})],w=1.3)
        L("agr4","I'd enjoy working with dairy cows, pigs or poultry.",{"agri":1,"physical":1},gate=G("agri",">",.5))
    # ---- style ----
    L("ppl1","I'm energized by talking with people all day.",{"people":1},pair="ppl2")
    L("ppl2","I prefer working on my own tasks with little interaction.",{"people":-1},pair="ppl1")
    L("lead1","I'd like to lead a team: schedules, coaching, solving staff problems.",{"leadership":1,"a_gm":1},pair="lead2")
    L("lead2","I'd rather be great at my own work than manage others.",{"leadership":-1,"a_tf":1},pair="lead1")
    C("lead3","In five years, where do you want to be?",
      [("Manager of a hotel, branch, farm or department",{"leadership":.9,"a_gm":.9}),("A trusted specialist in my area",{"a_tf":.9,"leadership":.2}),
       ("Running my own business",{"a_ec":.95,"a_au":.95}),("Working abroad and saving",{"abroad":.9,"a_se":.5}),
       ("In a stable government post",{"a_se":.95,"a_sv":.7}),("A job that leaves time for family",{"a_ls":.95})],w=1.3)
    L("rou1","I like clear procedures and doing things the same way each time.",{"routine":1,"C":1},pair="rou2")
    L("rou2","I get bored if my tasks repeat every day.",{"routine":-1},pair="rou1")
    L("pac1","I do my best when it's busy and everything moves fast.",{"pace":1},pair="pac2")
    L("pac2","I prefer a calm, steady workplace.",{"pace":-1,"a_se":1},pair="pac1")
    L("trv1","I'd enjoy work that keeps me traveling or visiting different places.",{"travel":1},pair="trv2")
    L("trv2","I want to report to the same place every day.",{"travel":-1},pair="trv1")
    C("sh1","Which schedule could you live with?",[("Office hours, weekdays only",{"shifts":.05,"a_ls":.8}),("Some weekends or holidays",{"shifts":.4}),
        ("Rotating shifts including nights",{"shifts":.8}),("Long contracts with no days off for months",{"shifts":.95,"abroad":.7})],w=1.3)
    L("sh2","Working on holidays when others are off is fine with me.",{"shifts":1},pair="sh3")
    L("sh3","I need my nights and weekends free.",{"shifts":-1,"a_ls":1},pair="sh2")
    L("abr1","I'd work abroad for a few years if it meant much higher pay.",{"abroad":1},pair="abr2")
    L("abr2","Being far from family for months would be too hard for me.",{"abroad":-1,"a_ls":1},pair="abr1")
    C("abr3","Which sounds most like you?",[("I want to build my career here at home",{"abroad":.05}),("Abroad for a few years, then come home",{"abroad":.7,"a_se":.5}),
        ("I'd like to move abroad for good",{"abroad":.95}),("I'd work on ships or contracts, then rest at home",{"abroad":.85,"shifts":.85})],w=1.3)
    L("amb1","I like solving problems that have no clear instructions.",{"ambiguity":1},pair="amb2")
    L("amb2","I prefer knowing exactly what's expected of me.",{"ambiguity":-1,"routine":1},pair="amb1")
    # ---- anchors ----
    Fc("anc1",("Becoming an expert in my area","a_tf"),("Running a team or business unit","a_gm"))
    Fc("anc2",("Freedom to work my own way","a_au"),("A secure, predictable job","a_se"))
    Fc("anc3",("Building something of my own","a_ec"),("Work that clearly helps people","a_sv"))
    Fc("anc4",("Tough challenges that stretch me","a_ch"),("A job that fits around family life","a_ls"))
    Fc("anc5",("A secure, predictable job","a_se"),("Starting a venture, even if risky","a_ec"))
    Fc("anc6",("Serving my community or province","a_sv"),("Getting promoted fast","v_recognition"))
    L("ancL1","I'd take lower pay for a regular or government position.",{"a_se":1})
    L("ancL2","I often think about starting my own business.",{"a_ec":1,"E":1})
    L("ancL3","It matters to me that my work helps farmers, communities or my hometown." if not tour else
      "It matters to me that my work helps my community or promotes my province.",{"a_sv":1,"S":1})
    L("ancL4","I get bored once a job stops being hard.",{"a_ch":1})
    L("ancL5","Time with family matters more to me than a bigger title or paycheck.",{"a_ls":1,"v_recognition":-1})
    L("ancL6","I dislike being told exactly how to do my work.",{"a_au":1})
    L("val1","Titles, promotions and recognition matter a lot to me.",{"v_recognition":1})
    L("val2","A friendly, close team matters more to me than the work itself.",{"v_relationships":1})
    # ---- RIASEC ----
    for d,a,b in [("R","Fixing, building or operating things with my hands","Outdoor or hands-on work"),
                  ("I","Figuring out why something happens and testing ideas","Reading and learning about how things work"),
                  ("A","Designing or decorating something original","Work where taste and style matter"),
                  ("S","Teaching, helping or caring for people","Work where I help someone every day"),
                  ("E","Leading, selling or persuading","Starting projects and getting people on board"),
                  ("C","Organizing records, schedules and stock","Making sure everything is accurate and in order")]:
        L(f"ria_{d}1",f"I enjoy: {a.lower()}.",{d:1}); L(f"ria_{d}2",f"I'd like: {b.lower()}.",{d:1})
    return Q

def add_tiebreaks(Q, data):
    title={j["id"]:j["title"] for j in data["jobs"]}
    short=lambda t: re.sub(r"\s*\(.*?\)","",t)
    for c,ms in data["clusters"].items():
        opts=[{"label":short(title[m]),"effect":{},"weight":0,"boost":[m]} for m in ms]
        opts.append({"label":"None of these appeal to me","effect":{},"weight":0,"boost":[],"penalize":ms})
        Q.append({"id":"tb_"+c,"type":"tiebreak","text":"Several close matches are similar. Which appeals most?","dims":[],"options":opts,"cluster":c})

def discrim(Q, data, dims):
    jobs=data["jobs"]
    for q in Q:
        if q["type"] not in ("likert","choice","forced"): continue
        sds=[]
        for d in q["dims"]:
            xs=[j["traits"][d] for j in jobs]; mu=sum(xs)/len(xs); sds.append(math.sqrt(sum((x-mu)**2 for x in xs)/len(xs)))
        q["discrimination"]=round(min(1,(sum(sds)/len(sds))/0.3),2) if sds else 0

for field in ("tourism_hospitality","agribusiness"):
    data,dims=build(field)
    Q=bank(field,dims); add_tiebreaks(Q,data); discrim(Q,data,dims)
    ids=[q["id"] for q in Q]; assert len(ids)==len(set(ids))
    for q in Q:
        for o in q["options"]:
            for d in o.get("effect",{}): assert d in dims,(q["id"],d)
    json.dump(data,open(str(HERE.parent/f"data/jobs_{field}.json"),"w"),ensure_ascii=False,separators=(",",":"))
    json.dump({"version":"fields-v1","field":field,"questions":Q},open(str(HERE.parent/f"data/questions_{field}.json"),"w"),ensure_ascii=False,separators=(",",":"))
    V={j["id"]:[j["traits"][d] for d in dims] for j in data["jobs"]}
    pairs=sorted((math.dist(V[a],V[b]),a,b) for a,b in combinations(V,2))
    print(field,len(data["jobs"]),"jobs",len(Q),"questions",len(data["clusters"]),"clusters; closest:",[(round(d,3),a,b) for d,a,b in pairs[:4]])
