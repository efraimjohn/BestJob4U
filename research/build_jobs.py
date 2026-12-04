"""Phase 1: build the tech-role dataset (jobs.json, jobs.csv, sources.json).
Pay = PH monthly base for a senior (~6-10 yrs) hire, in PHP thousands.
conf: S = role-specific figure in a source, A = anchored on adjacent sourced roles, E = rubric estimate.
"""
HERE = __import__("pathlib").Path(__file__).resolve().parent
import json, csv

SOURCES = {
 "onet": ("O*NET OnLine — Computer & Mathematical job family; RIASEC interest profiles", "https://www.onetonline.org/find/family?f=15"),
 "bls_ooh": ("BLS Occupational Outlook Handbook — Computer & IT (May 2025 median pay)", "https://www.bls.gov/ooh/computer-and-information-technology/home.htm"),
 "bls_proj": ("BLS Employment Projections 2024–34 (AI & IT occupations)", "https://www.bls.gov/opub/ted/2026/artificial-intelligence-information-technology-and-employment-2024-34.htm"),
 "so25": ("Stack Overflow Developer Survey 2025 — salary by developer type", "https://survey.stackoverflow.co/2025/work"),
 "wef25": ("WEF Future of Jobs Report 2025 — fastest-growing jobs", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/2-jobs-outlook/"),
 "li26": ("LinkedIn Jobs on the Rise 2026 (US) — AI engineer #1, AI consultant #2, AI/ML researcher, founder", "https://digital-release.newsnationnow.com/business/fastest-growing-jobs-linkedin/amp"),
 "pave": ("Pave Hot Jobs Index Q3 2026 — hottest/cooling tech job families", "https://keyt.com/stacker-jobs/2026/11/18/the-rise-of-specialized-jobs-in-the-ai-era/"),
 "roadmap": ("roadmap.sh role-based roadmaps", "https://roadmap.sh/"),
 "sfia": ("SFIA 9 — levels of responsibility", "https://sfia-online.org/en/sfia-9/responsibilities"),
 "rw_ph": ("Robert Walters Philippines — 2026 hiring guide & data engineer salary page", "https://www.robertwalters.com.ph/insights/hiring-advice/blog/philippines-hiring-guide-and-trends-2026.html"),
 "mp_ph": ("Michael Page Philippines — 2026 salary guide excerpts, job listings, JobStreet estimates", "https://www.michaelpage.com.ph/jobs/it/philippines"),
 "jobstreet": ("JobStreet PH salary insights (employer-disclosed ranges, 2026)", "https://ph.jobstreet.com/career-advice/role/site-reliability-engineer/salary"),
 "indeed_ph": ("Indeed PH / PayScale PH salary data (2026)", "https://ph.indeed.com/career/salesforce-developer/salaries"),
 "ph_aggr": ("PH 2026 salary aggregators (itsourcecode, stackspace, devwithzach) — lower confidence", "https://itsourcecode.com/blogs/how-much-does-a-software-engineer-earn-in-the-philippines-2026-guide/"),
 "fullscale": ("Full Scale — In-demand IT jobs in the Philippines 2026 (350+ PH employees' pay)", "https://fullscale.io/blog/in-demand-it-jobs-in-the-philippines/"),
 "ibpap": ("IBPAP IT-BPM Roadmap 2028 updates — shift to analytics, BI, PM, transformation roles", "https://www.sunstar.com.ph/cebu/it-bpm-eyes-42b-exports-near-2-million-jobs-in-2026"),
 "fde": ("Forward Deployed Engineer growth — Indeed postings ~19x YoY (Jan 2026)", "https://thenextweb.com/news/new-ai-jobs-evangelist-philosopher-vibecoder-fde"),
 "ph_tt": ("2026 PH Tech & Transformation salary guide (executive search firm; monthly PHP '000)", "https://www.scribd.com/document/1073809925/2026-Salary-Guide"),
 "jp_listings": ("Japanese-bilingual IT listings, Metro Manila 2026 — e.g. Japanese SAP ABAP Developer, Taguig/Cebu, ₱150–200k, JLPT N3–N1 (expat.com); Fujitsu PH bilingual pool N3–N1", "https://www.expat.com/en/jobs/asia/philippines/107-developer/705967-japanese-sap-abap-developer.html"),
 "permhunt": ("Permhunt 2026 PH salary guides (product managers, data engineers)", "https://permhunt.com/blog/2026-salary-guide-product-managers-philippines"),
}

SO = {"exec":139218,"em":130000,"fin":103757,"cloud":103112,"arch":102000,"pm":100000,"applied":96945,
      "sec":96146,"founder":92786,"aiml":89427,"devops":87011,"dba":85168,"ds":82910,"de":81210,
      "embedded":81210,"backend":79742,"desktop":72958,"fullstack":72509,"game":70794,"mobile":69609,
      "proj":68924,"aiapps":62767,"support":62648,"analyst":62625,"frontend":62015,"ux":60000,"qa":57442,
      "academic":57179,"sysadmin":55148, None: None}
BLS = {"research":140300,"netarch":134050,"prog":100390,"support":62890,"sysan":105850,"dba":126760,
       "infosec":129180,"netadmin":99130,"swdev":134040,"web":99520,"ds":112590, None: None}
BLS_GROWTH = {"ds":33.5,"infosec":28.5,"research":19.7,"swdev":15.8}

FAM = {
 "SWE":"Software Engineering","ARCH":"Architecture & Technical Leadership","INFRA":"Cloud, Infra & Ops",
 "SEC":"Cybersecurity","DATA":"Data & Analytics","AI":"AI & Machine Learning","QA":"Quality & Testing",
 "PROD":"Product & Design","MGMT":"Engineering & IT Management","BIZ":"Business Analysis, Enterprise Platforms & Consulting",
 "CUST":"Customer-Facing Technical","SUP":"IT Support & Service","CONT":"Content, Education & Advocacy",
 "RES":"Research & Academia","IND":"Independent & Entrepreneurial","DOM":"Domain Specialist Tech",
}

# id, title, fam, soc, riasec, so_key, bls_key, ph_lo, ph_hi, conf, demand, remote(0-1), ph_presence, min_yrs, track, src, summary
R = [
# ---------- Software Engineering ----------
("backend_eng","Backend Engineer","SWE","15-1252","ICR","backend","swdev",100,180,"S","stable",0.8,"high",0,"IC","mp_ph ph_aggr roadmap","Builds server-side services, APIs and business logic."),
("frontend_eng","Frontend Engineer","SWE","15-1254","ICA","frontend","web",90,160,"S","cooling",0.85,"high",0,"IC","ph_tt pave roadmap","Builds browser UIs, component systems and client-side performance."),
("fullstack_eng","Full-Stack Engineer","SWE","15-1252","ICR","fullstack","swdev",100,180,"S","stable",0.85,"high",0,"IC","mp_ph roadmap","Owns features end to end across UI, API and database."),
("mobile_native","Native Mobile Engineer (iOS / Android)","SWE","15-1252","ICR","mobile","swdev",90,170,"A","stable",0.75,"medium",0,"IC","so25 roadmap","Builds native apps in Swift or Kotlin, close to the platform."),
("mobile_cross","Cross-Platform Mobile Engineer (Flutter/React Native)","SWE","15-1252","ICR","mobile","swdev",85,160,"A","stable",0.8,"medium",0,"IC","roadmap","Ships one codebase to iOS and Android."),
("enterprise_app_dev","Enterprise Application Developer (Java/.NET)","SWE","15-1252","ICR","desktop","swdev",90,150,"S","stable",0.55,"high",0,"IC","mp_ph so25","Builds and maintains large corporate systems (banking, insurance, ERP-adjacent)."),
("ecommerce_dev","E-commerce Platform Developer (SAP Commerce, Salesforce Commerce, Shopify Plus)","SWE","15-1252","ICR","backend","swdev",90,160,"A","stable",0.6,"medium",2,"IC","indeed_ph mp_ph","Customizes commerce platforms: catalog, checkout, promotions, integrations."),
("integration_eng","Integration / Middleware Engineer (MuleSoft, Kafka, iPaaS)","SWE","15-1252","ICR","backend","swdev",100,170,"A","growing",0.65,"medium",2,"IC","mp_ph","Connects systems via APIs, events and integration platforms."),
("payments_eng","Payments / Fintech Engineer","SWE","15-1252","ICR","fin","swdev",120,220,"A","growing",0.65,"medium",3,"IC","wef25 so25","Builds money-movement, ledgers, fraud and compliance-heavy systems."),
("embedded_eng","Embedded / Firmware Engineer","SWE","17-2061","IRC","embedded","swdev",80,150,"E","stable",0.3,"medium",0,"IC","so25","Writes low-level code for microcontrollers and devices (C/C++/Rust)."),
("systems_programmer","Systems Programmer (OS, runtimes, databases)","SWE","15-1252","ICR","backend","swdev",120,220,"E","stable",0.7,"low",3,"IC","so25","Builds low-level infrastructure software where performance and correctness dominate."),
("compiler_eng","Compiler / Programming Languages Engineer","SWE","15-1252","ICR","backend","swdev",130,250,"E","stable",0.7,"low",4,"IC","so25","Works on compilers, interpreters, VMs and language tooling."),
("perf_eng","Performance Engineer","SWE","15-1252","ICR","backend","swdev",110,190,"E","stable",0.7,"low",4,"IC","so25","Profiles and optimizes latency, throughput and resource use."),
("game_dev","Game Developer (Gameplay)","SWE","15-1255.01","AIR","game","swdev",70,140,"E","growing",0.55,"low",0,"IC","so25 roadmap","Implements gameplay systems in Unity/Unreal."),
("graphics_eng","Graphics / Engine Programmer","SWE","15-1252","IRA","game","swdev",90,180,"E","stable",0.6,"low",3,"IC","so25","Builds rendering pipelines, shaders and engine internals."),
("game_server_dev","Server-Side Game Developer","SWE","15-1252","ICR","game","swdev",90,170,"E","stable",0.7,"low",2,"IC","roadmap","Builds multiplayer backends, matchmaking and live-ops services."),
("xr_dev","AR/VR/XR Developer","SWE","15-1252","IAR","game","swdev",80,160,"E","stable",0.6,"low",1,"IC","so25","Builds immersive and spatial-computing apps."),
("blockchain_eng","Blockchain / Smart Contract Engineer","SWE","15-1299.07","ICR","backend","swdev",120,250,"E","cooling",0.9,"low",2,"IC","onet roadmap","Writes on-chain programs and decentralized app backends."),
("lowcode_dev","Low-Code / Power Platform Developer","SWE","15-1252","CIR","fullstack","swdev",75,110,"S","growing",0.6,"medium",0,"IC","mp_ph","Builds business apps and automations on Power Apps, OutSystems, etc."),
("rpa_dev","RPA / Intelligent Automation Developer","SWE","15-1252","CIR","backend","swdev",70,130,"A","stable",0.6,"high",0,"IC","ibpap","Automates back-office processes with UiPath/Automation Anywhere + AI."),
("mainframe_dev","Mainframe / COBOL Developer","SWE","15-1251","CIR","desktop","prog",80,150,"E","stable",0.5,"medium",2,"IC","bls_ooh","Maintains core banking/insurance systems on mainframes."),
("robotics_sw","Robotics Software Engineer","SWE","15-1252","IRC","embedded","swdev",90,170,"E","growing",0.3,"low",2,"IC","wef25","Builds perception, planning and control software for robots."),
("automotive_sw","Automotive / Vehicle Software Engineer","SWE","15-1252","IRC","embedded","swdev",90,170,"E","growing",0.3,"low",2,"IC","wef25","Builds in-vehicle, EV and autonomy software under safety standards."),
("hpc_eng","Scientific / HPC Software Engineer","SWE","15-1252","ICR","backend","swdev",100,180,"E","stable",0.6,"low",3,"IC","so25","Builds simulation and high-performance computing software."),
("search_eng","Search & Relevance Engineer","SWE","15-1252","ICR","backend","swdev",120,220,"E","growing",0.75,"low",3,"IC","so25","Builds search, ranking and retrieval systems (increasingly RAG)."),
("dev_tools_eng","Developer Tools / Developer Experience Engineer","SWE","15-1252","ICR","backend","swdev",120,210,"E","growing",0.8,"low",4,"IC","so25","Builds internal tooling, CI, SDKs and workflows for other engineers."),
("web_dev_cms","Web Developer (CMS/WordPress/Agency)","SWE","15-1254","CIA","frontend","web",50,100,"A","cooling",0.9,"high",0,"IC","jobstreet bls_ooh","Builds marketing sites and CMS-driven web properties."),
# ---------- Architecture & Tech Leadership ----------
("tech_lead","Tech Lead","ARCH","15-1252","EIC","backend","swdev",150,240,"A","stable",0.7,"high",6,"Hybrid","ph_aggr stackspace","Leads technical direction of a team while still coding."),
("staff_eng","Staff / Principal Engineer","ARCH","15-1252","ICE","arch","swdev",220,350,"A","stable",0.8,"low",8,"IC","ph_aggr","Senior IC shaping architecture and standards across teams."),
("software_architect","Software Architect","ARCH","15-1299.08","ICE","arch","swdev",160,260,"A","stable",0.65,"high",8,"IC","mp_ph roadmap","Designs application structure, patterns and technical roadmaps."),
("solutions_architect","Solutions Architect","ARCH","15-1299.08","IEC","arch","swdev",115,180,"S","growing",0.6,"high",6,"Hybrid","mp_ph","Designs end-to-end solutions for business needs, often pre/post-sales."),
("enterprise_architect","Enterprise Architect","ARCH","15-1299.08","ECI","arch","sysan",300,460,"S","stable",0.5,"medium",12,"Hybrid","mp_ph","Aligns the whole organization's systems, data and capabilities to strategy."),
("cloud_architect","Cloud Architect","ARCH","15-1241","ICE","cloud","netarch",180,300,"A","growing",0.7,"high",8,"IC","rw_ph fullscale","Designs cloud landing zones, networking, security and cost models."),
("data_architect","Data Architect","ARCH","15-1243","ICE","de","dba",180,300,"A","growing",0.65,"medium",8,"IC","rw_ph","Designs data platforms, models and governance."),
("security_architect","Security Architect","ARCH","15-1212","ICE","sec","infosec",290,330,"S","growing",0.6,"medium",10,"IC","mp_ph","Designs security controls into systems and infrastructure."),
("integration_architect","Integration Architect","ARCH","15-1299.08","ICE","arch","swdev",170,280,"E","growing",0.6,"medium",8,"IC","mp_ph","Designs how systems talk: APIs, events, iPaaS and data flows."),
("network_architect","Network Architect","ARCH","15-1241","ICR","cloud","netarch",150,250,"E","stable",0.45,"medium",8,"IC","bls_ooh","Designs WAN/LAN, SD-WAN and data-center networks."),
# ---------- Cloud, Infra & Ops ----------
("devops_eng","DevOps Engineer","INFRA","15-1244","CIR","devops","netadmin",150,250,"S","growing",0.75,"high",2,"IC","fullscale mp_ph roadmap","Automates build, deploy and infrastructure pipelines."),
("sre","Site Reliability Engineer","INFRA","15-1244","ICR","devops","netadmin",100,160,"S","growing",0.7,"medium",3,"IC","jobstreet","Runs production with SLOs, automation and incident response."),
("platform_eng","Platform Engineer","INFRA","15-1244","ICR","cloud","netadmin",150,250,"A","growing",0.75,"medium",4,"IC","fullscale","Builds the internal developer platform (Kubernetes, golden paths)."),
("cloud_eng","Cloud Engineer","INFRA","15-1244","CIR","cloud","netadmin",100,180,"S","growing",0.7,"high",2,"IC","mp_ph rw_ph","Builds and operates workloads on AWS/Azure/GCP."),
("devsecops_eng","DevSecOps Engineer","INFRA","15-1212","CIR","devops","infosec",150,250,"A","growing",0.7,"medium",4,"IC","roadmap fullscale","Builds security into CI/CD and cloud automation."),
("mlops_eng","MLOps / LLMOps Engineer","AI","15-1244","ICR","aiml","swdev",150,260,"A","growing",0.8,"low",3,"IC","roadmap mp_ph","Deploys, monitors and scales models and AI pipelines."),
("network_eng","Network Engineer","INFRA","15-1241","RCI","sysadmin","netadmin",70,140,"A","stable",0.35,"high",0,"IC","roadmap bls_ooh","Configures and operates routers, switches, firewalls and VPNs."),
("sysadmin","Systems Administrator (Linux/Windows)","INFRA","15-1244","CRI","sysadmin","netadmin",60,120,"A","cooling",0.45,"high",0,"IC","so25 bls_ooh","Keeps servers, identity and core services running."),
("dba","Database Administrator","INFRA","15-1242","CIR","dba","dba",80,150,"A","stable",0.6,"medium",2,"IC","so25 bls_ooh","Operates, tunes, backs up and secures databases."),
("finops","FinOps / Cloud Cost Analyst","INFRA","13-2051","CEI","cloud",None,90,160,"E","growing",0.75,"low",3,"IC","fullscale","Optimizes cloud spend and builds cost accountability."),
("release_eng","Build & Release Engineer","INFRA","15-1252","CRI","devops","swdev",80,150,"E","stable",0.65,"medium",2,"IC","roadmap","Owns build systems, versioning and release trains."),
("observability_eng","Observability Engineer","INFRA","15-1244","ICR","devops","netadmin",120,210,"E","growing",0.75,"low",4,"IC","roadmap","Builds metrics, logs, tracing and alerting platforms."),
("noc_eng","NOC / Infrastructure Operations Engineer","INFRA","15-1231","RCI","sysadmin","support",40,80,"E","stable",0.3,"high",0,"IC","ibpap","Monitors networks and infrastructure 24/7 and handles first response."),
("datacenter_eng","Data Center Engineer","INFRA","15-1231","RCI","sysadmin","netadmin",60,120,"E","growing",0.05,"medium",1,"IC","wef25","Builds and maintains physical data-center infrastructure (AI boom)."),
("virtualization_eng","Virtualization / Storage Engineer","INFRA","15-1244","CRI","sysadmin","netadmin",70,130,"E","cooling",0.45,"medium",2,"IC","bls_ooh","Runs VMware/Hyper-V, SAN/NAS and backup platforms."),
("telecom_eng","Telecommunications Engineer","INFRA","15-1241.01","RIC","cloud","netarch",70,140,"E","stable",0.3,"medium",1,"IC","onet","Designs and runs voice, mobile and carrier networks."),
# ---------- Cybersecurity ----------
("soc_analyst","SOC Analyst","SEC","15-1212","CIR","sec","infosec",65,110,"S","growing",0.45,"high",0,"IC","mp_ph bls_proj","Monitors alerts, triages incidents and escalates threats."),
("security_eng","Security Engineer","SEC","15-1212","ICR","sec","infosec",150,250,"S","growing",0.65,"medium",3,"IC","fullscale bls_proj","Builds and runs security tooling and controls."),
("appsec_eng","Application / Product Security Engineer","SEC","15-1212","ICR","sec","infosec",150,250,"A","growing",0.75,"low",4,"IC","mp_ph","Secures code via reviews, threat modeling and secure SDLC."),
("cloud_sec_eng","Cloud Security Engineer","SEC","15-1212","ICR","sec","infosec",100,140,"S","growing",0.7,"medium",3,"IC","mp_ph rw_ph","Secures cloud accounts, IAM, networking and workloads."),
("pentester","Penetration Tester / Ethical Hacker","SEC","15-1212","IRC","sec","infosec",100,180,"A","growing",0.7,"medium",2,"IC","roadmap","Attacks systems legally to find and report vulnerabilities."),
("red_team","Red Team Operator","SEC","15-1212","IRE","sec","infosec",150,260,"E","growing",0.65,"low",5,"IC","bls_proj","Emulates real adversaries end to end."),
("threat_intel","Threat Intelligence Analyst","SEC","15-1212","ICE","sec","infosec",100,170,"A","growing",0.65,"low",3,"IC","mp_ph","Researches threat actors and turns findings into defenses."),
("dfir","Incident Responder / Digital Forensics (DFIR)","SEC","15-1212","ICR","sec","infosec",120,200,"E","growing",0.55,"low",3,"IC","bls_proj","Investigates breaches, contains incidents and preserves evidence."),
("grc_analyst","GRC / Cyber Risk & Compliance Analyst","SEC","15-1212","CEI","sec","infosec",80,150,"A","growing",0.6,"high",2,"IC","rw_ph","Maps controls to frameworks (ISO 27001, NIST, PCI) and manages risk."),
("iam_eng","Identity & Access Management Engineer","SEC","15-1212","CIR","sec","infosec",100,180,"E","growing",0.65,"medium",3,"IC","bls_proj","Runs SSO, MFA, privileged access and identity governance."),
("vuln_mgmt","Vulnerability Management Analyst","SEC","15-1212","CIR","sec","infosec",80,140,"E","stable",0.65,"medium",2,"IC","bls_proj","Scans, prioritizes and tracks remediation of vulnerabilities."),
("malware_analyst","Malware Analyst / Reverse Engineer","SEC","15-1212","IRC","sec","infosec",130,230,"E","stable",0.65,"low",4,"IC","bls_proj","Disassembles malicious code to understand and stop it."),
("ot_security","OT / ICS Security Engineer","SEC","15-1212","RIC","sec","infosec",120,220,"E","growing",0.3,"low",4,"IC","wef25","Secures industrial control systems, utilities and plants."),
("ai_red_team","AI Red Teamer / AI Security Specialist","SEC","15-1212","IRE","sec","infosec",150,280,"E","growing",0.8,"low",3,"IC","roadmap li26","Attacks AI systems (prompt injection, jailbreaks, data leakage) to harden them."),
("security_consultant","Cybersecurity Consultant","SEC","15-1212","EIC","sec","infosec",85,160,"S","growing",0.5,"high",3,"Client","mp_ph","Advises clients on security posture, assessments and programs."),
# ---------- Data & Analytics ----------
("data_analyst","Data Analyst","DATA","15-2051.01","CIE","analyst","ds",50,90,"S","growing",0.65,"high",0,"IC","jobstreet indeed_ph wef25","Turns data into answers with SQL, spreadsheets and dashboards."),
("bi_dev","BI Developer / BI Analyst","DATA","15-2051.01","CIE","analyst","ds",80,130,"S","growing",0.65,"high",1,"IC","mp_ph wef25 roadmap","Builds semantic models and dashboards (Power BI, Tableau)."),
("data_eng","Data Engineer","DATA","15-1243","ICR","de","dba",120,250,"S","growing",0.75,"high",1,"IC","rw_ph mp_ph permhunt","Builds pipelines, warehouses and lakehouses that feed analytics and AI."),
("analytics_eng","Analytics Engineer","DATA","15-1243","ICE","de","dba",120,200,"A","growing",0.8,"medium",2,"IC","ph_aggr","Models clean, tested data in the warehouse (dbt) for analysts."),
("data_scientist","Data Scientist","DATA","15-2051","ICR","ds","ds",120,200,"A","growing",0.75,"medium",1,"IC","bls_proj wef25","Uses statistics and ML to predict, experiment and explain."),
("product_analyst","Product Analyst","DATA","15-2051.01","IEC","analyst","ds",70,130,"E","growing",0.75,"medium",1,"IC","so25","Measures product usage, runs A/B tests and informs roadmap."),
("marketing_analytics","Marketing Analytics Specialist","DATA","13-1161","ECI","analyst",None,60,120,"A","growing",0.75,"high",1,"IC","pave","Measures campaigns, attribution and customer behavior."),
("data_governance","Data Governance / Data Quality Specialist","DATA","15-1243","CEI","analyst","dba",80,150,"A","growing",0.6,"medium",3,"IC","pave","Defines data ownership, quality rules, catalogs and privacy controls."),
("mdm_specialist","Master Data Management Specialist","DATA","15-1243","CIE","analyst","dba",40,90,"S","stable",0.5,"high",1,"IC","mp_ph","Maintains golden records for customers, products and suppliers."),
("db_developer","Database / SQL Developer","DATA","15-1243","CIR","dba","dba",70,130,"E","stable",0.65,"high",1,"IC","so25","Writes stored procedures, schemas and data access logic."),
("or_analyst","Operations Research / Optimization Analyst","DATA","15-2031","ICE","ds",None,90,170,"E","growing",0.65,"low",2,"IC","bls_proj","Builds optimization and simulation models for logistics, pricing, scheduling."),
("statistician","Statistician / Biostatistician","DATA","15-2041","ICR","ds",None,70,140,"E","stable",0.65,"low",2,"IC","onet","Designs studies and analyzes data rigorously (pharma, research, gov)."),
("quant_dev","Quantitative Developer","DATA","13-2099.01","ICE","fin",None,150,300,"E","stable",0.5,"low",3,"IC","so25","Builds pricing, risk and trading systems."),
("quant_analyst","Quantitative Analyst","DATA","13-2099.01","ICE","fin",None,130,260,"E","stable",0.5,"low",3,"IC","so25","Builds mathematical models for markets and risk."),
("gis_analyst","GIS / Geospatial Analyst","DATA","15-1299.02","RIC","analyst",None,40,90,"E","stable",0.55,"medium",0,"IC","onet","Maps and analyzes location data."),
# ---------- AI & ML ----------
("ai_engineer","AI Engineer (LLM / Agentic Apps)","AI","15-1252","ICR","aiapps","swdev",150,300,"A","hot",0.8,"medium",2,"IC","li26 pave mp_ph","Builds products on top of LLMs: RAG, agents, evals, tool use."),
("ml_engineer","Machine Learning Engineer","AI","15-1252","ICR","aiml","swdev",150,300,"A","hot",0.75,"medium",2,"IC","wef25 mp_ph","Trains, ships and maintains ML models in production."),
("applied_scientist","Applied Scientist","AI","15-1221","IRC","applied","research",180,350,"E","growing",0.65,"low",4,"IC","so25","Turns research into product-grade models; experiments heavy."),
("ai_researcher","AI / ML Research Scientist","AI","15-1221","IAR","applied","research",200,400,"E","hot",0.5,"low",5,"IC","li26 bls_proj","Advances model capabilities; publishes and runs large experiments."),
("cv_engineer","Computer Vision Engineer","AI","15-1252","IRC","aiml","swdev",130,250,"E","growing",0.65,"low",3,"IC","li26","Builds image/video understanding systems."),
("nlp_engineer","NLP / Speech Engineer","AI","15-1252","ICR","aiml","swdev",130,250,"E","growing",0.7,"low",3,"IC","li26","Builds language and speech models and pipelines."),
("ai_trainer","AI Trainer / Data Annotation Specialist","AI","15-2051","CIR","analyst",None,30,70,"E","growing",0.95,"high",0,"IC","li26","Creates and grades training data and model outputs (coding/expert annotation pays more)."),
("ai_product_mgr","AI Product Manager","AI","11-2021","EIC","pm",None,150,280,"E","hot",0.7,"low",5,"Hybrid","li26","Defines AI products, evals and responsible-use requirements."),
("ai_consultant","AI Consultant / Strategist","AI","13-1111","EIC","arch",None,130,250,"E","hot",0.6,"medium",5,"Client","li26 pave","Helps organizations pick, scope and deploy AI use cases."),
("ai_governance","AI Governance / Responsible AI Lead","AI","13-1111","ECI","sec",None,130,250,"E","growing",0.65,"low",6,"Hybrid","li26","Sets AI policy, risk assessments and regulatory compliance."),
("ai_transformation_lead","AI Transformation / Enablement Lead","AI","11-1021","ESC","pm",None,150,280,"E","hot",0.55,"medium",8,"Mgmt","pave ibpap","Drives AI adoption across business functions."),
# ---------- QA ----------
("sdet","QA Automation Engineer / SDET","QA","15-1253","CIR","qa","swdev",120,200,"S","stable",0.75,"high",1,"IC","ph_tt roadmap","Builds automated test frameworks and quality gates."),
("manual_qa","Manual QA / Software Tester","QA","15-1253","CRI","qa","swdev",35,65,"S","cooling",0.6,"high",0,"IC","ph_tt jobstreet rw_ph","Executes test cases and reports defects; most exposed to automation."),
("perf_tester","Performance / Load Test Engineer","QA","15-1253","ICR","qa","swdev",100,170,"E","stable",0.7,"medium",3,"IC","so25","Load-tests systems and finds scalability bottlenecks."),
("qa_lead","QA Lead / Test Manager","QA","15-1253","ECI","qa","swdev",120,200,"E","stable",0.6,"high",6,"Mgmt","ph_tt","Owns test strategy, quality metrics and the QA team."),
("ai_evals_eng","AI Evaluation / Quality Engineer","QA","15-1253","ICR","aiapps","swdev",130,250,"E","hot",0.8,"low",2,"IC","li26","Designs evals, benchmarks and regression suites for AI systems."),
("accessibility_specialist","Accessibility Specialist","QA","15-1255","SCA","ux","web",70,130,"E","growing",0.85,"low",2,"IC","so25","Audits and fixes products for WCAG compliance and inclusive use."),
# ---------- Product & Design ----------
("product_manager","Product Manager","PROD","11-2021","EIC","pm",None,120,180,"S","stable",0.7,"medium",3,"Hybrid","jobstreet permhunt so25","Decides what to build and why; owns outcomes and roadmap."),
("technical_pm","Technical Product Manager","PROD","11-2021","EIC","pm",None,130,200,"A","growing",0.7,"medium",4,"Hybrid","permhunt","PM for platform/API/developer products; deep technical fluency."),
("product_owner","Product Owner","PROD","11-2021","ECS","pm",None,100,120,"S","stable",0.6,"high",2,"Hybrid","permhunt","Owns backlog, stories and acceptance for a scrum team."),
("ux_designer","UX / Product Designer","PROD","15-1255","AIS","ux","web",80,130,"S","stable",0.75,"medium",0,"IC","jobstreet so25 roadmap","Designs user flows, wireframes and interfaces from research."),
("ui_designer","UI / Visual Designer","PROD","15-1255","AIC","ux","web",50,100,"A","cooling",0.8,"medium",0,"IC","jobstreet wef25","Crafts visual design, design systems and polish."),
("ux_researcher","UX Researcher","PROD","19-3032","ISA","ux",None,80,150,"E","stable",0.75,"low",2,"IC","so25","Runs interviews, usability tests and studies to guide product."),
("content_designer","UX Writer / Content Designer","PROD","27-3042","AIS","ux",None,60,120,"E","cooling",0.85,"low",1,"IC","wef25","Writes interface language and content strategy."),
("design_technologist","Design Technologist / UX Engineer","PROD","15-1254","AIR","frontend","web",100,170,"E","growing",0.8,"low",3,"IC","so25","Bridges design and code: prototypes, design-system components."),
("game_designer","Game Designer","PROD","15-1255.01","AEI","game",None,60,120,"E","stable",0.6,"low",1,"IC","onet","Designs game mechanics, levels, economies and player experience."),
("tech_artist","Technical Artist","PROD","27-1014","ARI","game",None,60,120,"E","stable",0.6,"low",2,"IC","so25","Bridges art and engineering in games: shaders, pipelines, tools."),
# ---------- Management ----------
("eng_manager","Engineering Manager","MGMT","11-3021","ESC","em",None,150,280,"S","stable",0.6,"high",7,"Mgmt","stackspace mp_ph so25","Leads engineers: hiring, growth, delivery and team health."),
("head_of_eng","Head / Director of Engineering","MGMT","11-3021","ECI","exec",None,300,500,"A","stable",0.5,"medium",12,"Mgmt","mp_ph ph_aggr","Runs an engineering org: strategy, budget, managers of managers."),
("cto","CTO","MGMT","11-3021","EIC","exec",None,230,500,"S","stable",0.5,"medium",12,"Mgmt","mp_ph","Owns technology vision and execution for a company."),
("cio_it_director","CIO / IT Director","MGMT","11-3021","ECI","exec",None,250,500,"A","stable",0.35,"medium",12,"Mgmt","mp_ph","Runs corporate IT: systems, vendors, budgets and governance."),
("head_of_data","Head of Data / Chief Data Officer","MGMT","11-3021","EIC","exec",None,350,460,"S","growing",0.5,"medium",12,"Mgmt","mp_ph","Owns data strategy, governance and insight delivery."),
("ciso","CISO / Head of Security","MGMT","11-3021","ECI","sec",None,180,350,"S","growing",0.45,"medium",12,"Mgmt","ph_tt","Owns security strategy, risk and the security organization."),
("it_project_mgr","IT Project Manager","MGMT","15-1299.09","ECI","proj",None,80,150,"S","stable",0.55,"high",3,"Mgmt","ibpap so25","Delivers projects on scope, time and budget."),
("program_mgr","Technical Program Manager","MGMT","15-1299.09","ECI","proj",None,130,230,"A","growing",0.6,"medium",6,"Mgmt","ibpap","Coordinates multi-team, cross-functional technical programs."),
("scrum_master","Scrum Master / Agile Coach","MGMT","13-1082","SEC","proj",None,95,160,"S","cooling",0.65,"high",2,"Hybrid","ph_tt","Facilitates agile teams and removes impediments."),
("delivery_mgr","Delivery Manager (IT Services)","MGMT","11-3021","ECS","proj",None,120,220,"A","stable",0.45,"high",8,"Mgmt","mp_ph","Owns client delivery, margins and teams in a services firm."),
("it_manager","IT Manager","MGMT","11-3021","ECR","proj",None,90,150,"S","stable",0.35,"high",6,"Mgmt","ph_aggr","Manages an organization's IT operations and staff."),
("itsm_manager","IT Service Management Manager (ITIL)","MGMT","11-3021","CES","support",None,120,200,"A","stable",0.45,"high",6,"Mgmt","mp_ph","Runs incident, change and service processes; SLAs and vendors."),
# ---------- Business / Enterprise platforms / Consulting ----------
("business_analyst","Business Analyst (IT)","BIZ","13-1111","ECI","analyst",None,100,215,"S","stable",0.55,"high",1,"Hybrid","ph_tt ibpap","Elicits requirements and translates business needs into specs."),
("systems_analyst","Systems Analyst","BIZ","15-1211","CIE","analyst","sysan",70,130,"A","stable",0.55,"high",2,"IC","bls_ooh","Analyzes and improves how systems support business processes."),
("tech_consultant","Technology Consultant","BIZ","13-1111","EIC","arch",None,80,160,"S","stable",0.45,"high",2,"Client","mp_ph","Advises and implements technology solutions for clients."),
("sap_functional","SAP Functional Consultant (FI/CO, SD, MM…)","BIZ","15-1211","CEI","analyst","sysan",80,170,"S","stable",0.5,"high",2,"Client","indeed_ph mp_ph","Configures SAP modules to business processes."),
("sap_technical","SAP Technical Consultant (ABAP/BTP)","BIZ","15-1252","CIR","desktop","swdev",80,160,"A","stable",0.5,"high",2,"IC","indeed_ph","Builds SAP extensions, interfaces and reports."),
("salesforce_dev","Salesforce Developer / Consultant","BIZ","15-1252","CIE","backend","swdev",80,140,"S","stable",0.65,"high",1,"IC","indeed_ph","Builds on Salesforce (Apex, LWC, flows) and configures CRM."),
("servicenow_dev","ServiceNow Developer","BIZ","15-1252","CIR","backend","swdev",90,120,"S","growing",0.65,"high",1,"IC","mp_ph indeed_ph","Builds ITSM/HR/workflow apps on ServiceNow."),
("dynamics_consultant","Microsoft Dynamics / Oracle ERP Consultant","BIZ","15-1211","CEI","analyst","sysan",80,160,"E","stable",0.55,"medium",2,"Client","mp_ph","Implements non-SAP ERP/CRM suites."),
("digital_transformation","Digital Transformation Consultant","BIZ","13-1111","EIC","arch",None,130,250,"A","growing",0.5,"high",6,"Client","mp_ph ibpap","Redesigns processes and operating models around technology."),
("it_auditor","IT Auditor","BIZ","13-2011","CEI","sec",None,70,150,"E","stable",0.45,"high",2,"IC","pave","Audits IT controls, SOX/ITGC and security compliance."),
("process_excellence","Process Improvement / Automation Analyst","BIZ","13-1111","CEI","analyst",None,60,120,"A","growing",0.55,"high",2,"IC","ibpap","Maps processes and drives lean/automation improvements."),
# ---------- Customer-facing technical ----------
("sales_engineer","Sales / Solutions Engineer (Pre-sales)","CUST","41-9031","ERI","arch",None,100,180,"S","hot",0.6,"medium",3,"Client","mp_ph pave","Demos, designs and wins deals with technical credibility."),
("fde","Forward Deployed Engineer","CUST","15-1252","EIR","aiapps","swdev",150,300,"E","hot",0.4,"low",3,"Client","fde pave roadmap","Embeds with customers to ship production code and deploy AI inside their systems."),
("tam","Technical Account Manager","CUST","41-9031","ESC","support",None,90,170,"A","hot",0.6,"medium",3,"Client","pave","Keeps key customers successful technically after the sale."),
("customer_success_eng","Customer Success / Implementation Engineer","CUST","15-1232","SER","support",None,80,140,"A","growing",0.7,"high",1,"Client","mp_ph","Onboards customers and configures/integrates the product."),
("gtm_engineer","GTM (Go-to-Market) Engineer","CUST","15-1252","EIC","fullstack",None,100,200,"E","hot",0.8,"low",2,"Hybrid","pave","Builds automations and data pipelines for sales and marketing."),
("devrel","Developer Advocate / DevRel","CONT","15-1252","SAE","fullstack","swdev",120,220,"E","stable",0.85,"low",4,"Hybrid","roadmap","Teaches developers your platform through content, talks and community."),
# ---------- Support ----------
("it_support","IT Support / Helpdesk Specialist","SUP","15-1232","RCS","support","support",25,45,"A","cooling",0.4,"high",0,"IC","rw_ph ibpap bls_ooh","Fixes user devices, accounts and everyday IT issues."),
("tech_support_eng","Technical Support Engineer (L2/L3)","SUP","15-1232","RCI","support","support",50,93,"S","stable",0.6,"high",1,"IC","mp_ph","Troubleshoots complex product issues and works with engineering."),
("app_support","Application / Production Support Engineer","SUP","15-1232","CRI","support","support",50,100,"A","stable",0.5,"high",1,"IC","mp_ph","Keeps business applications running; handles incidents and fixes."),
("m365_admin","Endpoint / Microsoft 365 Administrator","SUP","15-1244","CRI","sysadmin","netadmin",50,100,"E","stable",0.5,"high",1,"IC","bls_ooh","Manages devices, M365, Intune and collaboration tools."),
# ---------- Content / Education ----------
("tech_writer","Technical Writer","CONT","27-3042","ACI","support",None,60,120,"E","cooling",0.9,"medium",1,"IC","roadmap wef25","Writes docs, API references and guides."),
("docs_engineer","Documentation Engineer / Docs-as-Code","CONT","27-3042","AIC","backend",None,90,160,"E","stable",0.9,"low",3,"IC","roadmap","Builds documentation systems and writes developer docs."),
("tech_trainer","Technical Trainer / Bootcamp Instructor","CONT","25-1021","SAE","academic",None,60,130,"E","stable",0.7,"medium",4,"IC","onet","Teaches programming and tech skills to cohorts or employees."),
("course_creator","Tech Content Creator / Course Author","CONT","27-3043","AES","founder",None,40,300,"E","stable",1.0,"low",3,"Indie","so25","Earns from courses, videos or newsletters about tech (high variance)."),
# ---------- Research / Academia ----------
("cs_researcher","Computer Science Researcher","RES","15-1221","IAR","academic","research",100,200,"E","growing",0.5,"low",4,"IC","bls_ooh bls_proj","Investigates new computing methods in labs or industry research."),
("research_engineer","Research Engineer","RES","15-1221","IRC","applied","research",150,300,"E","growing",0.6,"low",3,"IC","so25","Builds the systems and experiments behind research teams."),
("cs_lecturer","CS Lecturer / Professor","RES","25-1021","SIA","academic",None,50,120,"E","stable",0.3,"medium",2,"IC","so25","Teaches and researches at a university."),
# ---------- Independent / Entrepreneurial ----------
("founder","Tech Startup Founder","IND","11-1011","EAI","founder",None,0,500,"E","growing",0.7,"medium",3,"Indie","li26 so25","Builds a company; income is highly variable and equity-driven."),
("indie_saas","Indie Hacker / Solo SaaS Builder","IND","15-1252","EAI","founder",None,0,400,"E","growing",1.0,"medium",3,"Indie","so25","Builds and sells your own small software products."),
("freelance_dev","Freelance / Contract Developer (Overseas Clients)","IND","15-1252","EIC","fullstack","swdev",220,500,"A","growing",1.0,"high",4,"Indie","ph_aggr","Sells development services directly to foreign clients, often in USD."),
("fractional_cto","Fractional CTO / Independent Tech Advisor","IND","11-3021","EIC","exec",None,200,500,"E","growing",0.9,"low",12,"Indie","li26","Gives part-time technical leadership to several startups."),
# ---------- Domain specialist ----------
("jp_bilingual_dev","Japanese-Bilingual Developer (Java / SAP, Japan clients)","DOM","15-1252","CIE","backend","swdev",150,200,"S","growing",0.3,"medium",3,"IC","jp_listings","Builds and maintains systems for Japanese clients from Metro Manila; JLPT N3 to apply, N2 for most dev roles."),
("health_informatics","Health Informatics Specialist","DOM","15-1211.01","CIS","analyst","sysan",60,120,"E","growing",0.55,"medium",2,"IC","onet ibpap","Builds and optimizes EHR and clinical data systems."),
("bioinformatics","Bioinformatics Engineer / Scientist","DOM","15-2099.01","IRC","ds",None,80,160,"E","growing",0.6,"low",2,"IC","onet","Analyzes genomic and biological data with code."),
("govtech_eng","GovTech / Public Digital Services Engineer","DOM","15-1252","SIC","fullstack","swdev",60,130,"E","growing",0.3,"medium",1,"IC","so25","Builds digital public services and government systems."),
("edtech_eng","EdTech Engineer","DOM","15-1252","SIA","fullstack","swdev",80,150,"E","stable",0.8,"low",1,"IC","so25","Builds learning platforms and educational products."),
("climate_tech","Climate / Energy Tech Software Engineer","DOM","15-1252","IRS","backend","swdev",90,170,"E","growing",0.65,"low",2,"IC","wef25","Builds software for renewables, grids, carbon accounting."),
("regtech","RegTech / Compliance Systems Engineer","DOM","15-1252","CIE","fin","swdev",100,180,"E","growing",0.6,"medium",3,"IC","wef25","Builds AML, KYC and regulatory reporting systems."),
]

DEMAND_RANK = {"hot":4,"growing":3,"stable":2,"cooling":1}

def remote_tag(r):
    return "Remote-friendly" if r >= 0.75 else ("Hybrid" if r >= 0.45 else "Mostly onsite")

jobs = []
for (jid,title,fam,soc,riasec,so_key,bls_key,lo,hi,conf,demand,remote,presence,min_yrs,track,src,summary) in R:
    srcs = src.split()
    assert all(s in SOURCES or s=="stackspace" for s in srcs), (jid, srcs)
    srcs = ["ph_aggr" if s=="stackspace" else s for s in srcs]
    regions = ["Global"]
    if presence in ("high","medium"): regions.insert(0,"PH")
    tags = regions + [remote_tag(remote), FAM[fam], {"IC":"Individual contributor","Mgmt":"Management","Hybrid":"Lead / hybrid","Client":"Client-facing","Indie":"Independent"}[track], demand.capitalize()]
    if min_yrs >= 8: tags.append("Senior-only")
    jobs.append({
        "id":jid,"title":title,"family":FAM[fam],"family_code":fam,
        "summary":summary,
        "onet_soc":soc,"riasec":riasec,
        "track":track,"min_years":min_yrs,
        "market":{
            "ph_senior_monthly_php":[lo*1000,hi*1000],
            "ph_mid_monthly_php_est":[round(lo*600/1000)*1000, round(hi*600/1000)*1000],
            "pay_confidence":{"S":"sourced","A":"anchored","E":"estimated"}[conf],
            "global_median_usd":SO[so_key],"global_median_basis":(f"Stack Overflow 2025 '{so_key}' type" if so_key else None),
            "us_median_usd":BLS[bls_key],"us_growth_2024_34_pct":BLS_GROWTH.get(bls_key) if bls_key in ("swdev","infosec","research","ds") else None,
            "demand":demand,"demand_rank":DEMAND_RANK[demand],
            "remote_friendliness":remote,
            "ph_market_presence":presence,
        },
        "tags":tags+(["Japanese required"] if jid=="jp_bilingual_dev" else []),
        "lang_req":({"ja":3} if jid=="jp_bilingual_dev" else {}),
        "sources":srcs,
    })

ids=[j["id"] for j in jobs]; assert len(ids)==len(set(ids))
json.dump({"version":"phase1-2026-11-27","notes":{
  "pay":"PH figures are monthly base for a senior (~6-10 yrs) hire in Metro Manila. Mid-level is estimated at 60%. 'sourced' = role-specific figure from a cited guide or job board; 'anchored' = derived from adjacent sourced roles; 'estimated' = rubric estimate, verify before relying on it.",
  "global":"global_median_usd is Stack Overflow 2025's worldwide median for the closest developer type (all experience levels). us_median_usd is BLS May 2025 median for the closest occupation.",
  "remote":"0-1 rubric score of how commonly the role is hired remote; based on role nature plus FlexJobs/remote-index trends, not a measured share.",
  "riasec":"Holland codes follow the closest O*NET occupation; for new roles they are analyst estimates."},
  "sources":{k:{"title":v[0],"url":v[1]} for k,v in SOURCES.items()},
  "families":FAM,"jobs":jobs}, open(str(HERE/"out/jobs.json"),"w"), indent=1, ensure_ascii=False)

with open(str(HERE/"out/jobs.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["id","title","family","track","min_years","ph_senior_low","ph_senior_high","pay_confidence","global_median_usd","us_median_usd","demand","remote","ph_presence","riasec","onet_soc","tags","sources","summary"])
    for j in jobs:
        m=j["market"]
        w.writerow([j["id"],j["title"],j["family"],j["track"],j["min_years"],*m["ph_senior_monthly_php"],m["pay_confidence"],m["global_median_usd"],m["us_median_usd"],m["demand"],m["remote_friendliness"],m["ph_market_presence"],j["riasec"],j["onet_soc"],"; ".join(j["tags"]),", ".join(j["sources"]),j["summary"]])

from collections import Counter
print(len(jobs),"jobs")
print(Counter(j["family"] for j in jobs))
print(Counter(j["market"]["pay_confidence"] for j in jobs))
print(Counter(j["market"]["demand"] for j in jobs))
