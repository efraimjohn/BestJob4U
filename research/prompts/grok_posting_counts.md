# Grok prompt: live job-posting counts per role (BestJob4U "Jobs" tab)

How to run: open a NEW Grok chat (DeepSearch on if available). Paste the PROMPT + BATCH 1 as one message. When it replies with "BATCH 1 DONE", send the next batch as its own message ("BATCH 2" + its lines), and so on through BATCH 10. Then send FINAL. Paste every CSV block back to Claude (or the FINAL one).

---

## PROMPT (send with BATCH 1)

You are collecting live job-posting COUNTS for a job-search app. This is counting, not research: for each role I give you exact URLs. Open each URL, read the total results number the site shows, and report it. Today is 2026-12-04.

Rules — follow all of them, every row:
1. Open every URL I give. Don't guess, estimate, or reuse a number from another role.
2. Record the total the site itself shows:
   - JobStreet: the "N jobs" total at the top of the results.
   - Indeed: the "N jobs" / "Page 1 of N jobs" total (if Indeed shows no total, count the results on page 1 and write it as "p1:N").
   - LinkedIn: the "N results" number at the top.
3. If a page fails, is blocked, or shows a login wall, write BLOCKED for that cell (not 0). If it loads and shows zero results, write 0.
4. Note the newest posting age you can see on the first page of JobStreet (e.g. "1h", "3d", "2w"); write "-" if none.
5. Copy role_id exactly as given. One CSV line per role. No commentary inside the CSV.
6. Work through the batch in order. After every role, check it has all 6 values before moving on.
7. Do not stop halfway. If you run out of space, end with "RESUME FROM <role_id>" and I'll reply "resume"; then continue from exactly that role without redoing finished rows.
8. End each batch with the line "BATCH N DONE: X/10 rows" (X = rows you completed).

Output format (a code block, header line included in every batch):
```
role_id,keyword,jobstreet_total,indeed_total,linkedin_total,newest_jobstreet,checked_at
```
checked_at = today's date (YYYY-MM-DD).

Each role line below is: field | role_id | keyword | market | title, then the 3 URLs to open.


## BATCH 1 of 10
- Tourism | travel_consultant | Travel Consultant | Philippines | Travel Consultant / Travel Agent
  - JobStreet: https://ph.jobstreet.com/travel-consultant-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Consultant&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Consultant&location=Philippines
- Tourism | travel_sales_global | Travel Sales | Philippines | Travel Sales Coordinator (global / luxury clients)
  - JobStreet: https://ph.jobstreet.com/travel-sales-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Sales&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Sales&location=Philippines
- Tourism | remote_travel_sales | Travel Sales | Philippines | Remote Travel Sales Specialist (foreign agencies)
  - JobStreet: https://ph.jobstreet.com/travel-sales-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Sales&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Sales&location=Philippines
- Tourism | corporate_travel | Corporate Travel | Philippines | Corporate Travel Administrator
  - JobStreet: https://ph.jobstreet.com/corporate-travel-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Corporate%20Travel&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Corporate%20Travel&location=Philippines
- Tourism | tour_coordinator | Tour Coordinator | Philippines | Tour Coordinator / Tour Operator Staff
  - JobStreet: https://ph.jobstreet.com/tour-coordinator-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Tour%20Coordinator&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Tour%20Coordinator&location=Philippines
- Tourism | tour_guide | Tour Guide | Philippines | Tour Guide (DOT-accredited)
  - JobStreet: https://ph.jobstreet.com/tour-guide-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Tour%20Guide&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Tour%20Guide&location=Philippines
- Tourism | cabin_crew | Cabin Crew | Philippines | Flight Attendant / Cabin Crew
  - JobStreet: https://ph.jobstreet.com/cabin-crew-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cabin%20Crew&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cabin%20Crew&location=Philippines
- Tourism | ground_staff | Passenger Service Agent | Philippines | Airport Ground Staff / Passenger Service Agent
  - JobStreet: https://ph.jobstreet.com/passenger-service-agent-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Passenger%20Service%20Agent&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Passenger%20Service%20Agent&location=Philippines
- Tourism | airline_reservations | Ticketing Agent | Philippines | Airline Reservations / Ticketing Agent
  - JobStreet: https://ph.jobstreet.com/ticketing-agent-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Ticketing%20Agent&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Ticketing%20Agent&location=Philippines
- Tourism | ota_support | Travel Account | Philippines | Travel Customer Support (OTA / cruise line contact center)
  - JobStreet: https://ph.jobstreet.com/travel-account-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Account&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Account&location=Philippines

## BATCH 2 of 10
- Tourism | events_coordinator | Events Coordinator | Philippines | Events / MICE Coordinator
  - JobStreet: https://ph.jobstreet.com/events-coordinator-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Events%20Coordinator&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Events%20Coordinator&location=Philippines
- Tourism | events_entrepreneur | Events Planner | Philippines | Events & Wedding Planner (own business)
  - JobStreet: https://ph.jobstreet.com/events-planner-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Events%20Planner&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Events%20Planner&location=Philippines
- Tourism | tourism_officer | Tourism Officer | Philippines | Tourism Operations Officer (LGU / DOT)
  - JobStreet: https://ph.jobstreet.com/tourism-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Tourism%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Tourism%20Officer&location=Philippines
- Tourism | destination_marketing | Tourism Marketing | Philippines | Destination / Tourism Marketing Specialist
  - JobStreet: https://ph.jobstreet.com/tourism-marketing-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Tourism%20Marketing&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Tourism%20Marketing&location=Philippines
- Tourism | front_office | Front Desk | Philippines | Hotel Front Office / Guest Services Agent
  - JobStreet: https://ph.jobstreet.com/front-desk-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Front%20Desk&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Front%20Desk&location=Philippines
- Tourism | guest_relations | Guest Relations | Philippines | Guest Relations Officer
  - JobStreet: https://ph.jobstreet.com/guest-relations-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Guest%20Relations&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Guest%20Relations&location=Philippines
- Tourism | hotel_sales | Hotel Sales | Philippines | Hotel / Resort Sales & Marketing Executive
  - JobStreet: https://ph.jobstreet.com/hotel-sales-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hotel%20Sales&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hotel%20Sales&location=Philippines
- Tourism | revenue_reservations | Reservations | Philippines | Hotel Reservations / Revenue Analyst
  - JobStreet: https://ph.jobstreet.com/reservations-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Reservations&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Reservations&location=Philippines
- Tourism | fnb_supervisor | Restaurant Supervisor | Philippines | Restaurant / F&B Supervisor (management trainee path)
  - JobStreet: https://ph.jobstreet.com/restaurant-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Restaurant%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Restaurant%20Supervisor&location=Philippines
- Tourism | culinary | Cook | Philippines | Cook / Chef (hotel, resort, restaurant)
  - JobStreet: https://ph.jobstreet.com/cook-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cook&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cook&location=Philippines

## BATCH 3 of 10
- Tourism | housekeeping_sup | Housekeeping Supervisor | Philippines | Housekeeping Supervisor
  - JobStreet: https://ph.jobstreet.com/housekeeping-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Housekeeping%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Housekeeping%20Supervisor&location=Philippines
- Tourism | hotel_manager | Hotel Manager | Philippines | Hotel / Resort Operations Manager
  - JobStreet: https://ph.jobstreet.com/hotel-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hotel%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hotel%20Manager&location=Philippines
- Tourism | cruise_guest_services | Cruise Guest Services | Cruise ship | Cruise Ship Guest Services (abroad)
  - JobStreet: https://ph.jobstreet.com/cruise-guest-services-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cruise%20Guest%20Services&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cruise%20Guest%20Services&location=Worldwide
- Tourism | japan_ssw_hotel | Hotel | Japan | Japan Hotel Worker (Specified Skilled Worker, accommodation)
  - JobStreet: https://ph.jobstreet.com/hotel-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hotel&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hotel&location=Japan
- Tourism | hospitality_instructor | Hospitality Instructor | Philippines | Tourism / Hospitality Instructor
  - JobStreet: https://ph.jobstreet.com/hospitality-instructor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hospitality%20Instructor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hospitality%20Instructor&location=Philippines
- Tourism | tourism_entrepreneur | Tourism | Philippines | Tourism Entrepreneur (tour agency, homestay, surf camp)
  - JobStreet: https://ph.jobstreet.com/tourism-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Tourism&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Tourism&location=Philippines
- Tourism | ecotourism_officer | Ecotourism | Philippines | Ecotourism / Protected Area Tourism Officer
  - JobStreet: https://ph.jobstreet.com/ecotourism-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Ecotourism&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Ecotourism&location=Philippines
- Tourism | casino_host | VIP Host | Philippines | Casino / Integrated Resort Host (VIP services)
  - JobStreet: https://ph.jobstreet.com/vip-host-jobs
  - Indeed: https://ph.indeed.com/jobs?q=VIP%20Host&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=VIP%20Host&location=Philippines
- Tourism | concierge | Concierge | Philippines | Concierge (hotel, residences)
  - JobStreet: https://ph.jobstreet.com/concierge-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Concierge&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Concierge&location=Philippines
- Tourism | duty_manager | Duty Manager | Philippines | Duty Manager / Front Office Manager
  - JobStreet: https://ph.jobstreet.com/duty-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Duty%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Duty%20Manager&location=Philippines

## BATCH 4 of 10
- Tourism | fnb_manager | Restaurant Manager | Philippines | Restaurant / F&B Outlet Manager
  - JobStreet: https://ph.jobstreet.com/restaurant-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Restaurant%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Restaurant%20Manager&location=Philippines
- Tourism | mice_sales | Events Sales | Philippines | MICE / Events Sales Manager
  - JobStreet: https://ph.jobstreet.com/events-sales-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Events%20Sales&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Events%20Sales&location=Philippines
- Tourism | flight_dispatcher | Flight Dispatcher | Philippines | Flight Dispatcher / Flight Operations Officer
  - JobStreet: https://ph.jobstreet.com/flight-dispatcher-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Flight%20Dispatcher&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Flight%20Dispatcher&location=Philippines
- Tourism | crew_scheduler | Crew Scheduler | Philippines | Airline Crew Scheduler / Crew Control
  - JobStreet: https://ph.jobstreet.com/crew-scheduler-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Crew%20Scheduler&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Crew%20Scheduler&location=Philippines
- Tourism | ramp_agent | Ramp Agent | Philippines | Ramp / Load Control Agent
  - JobStreet: https://ph.jobstreet.com/ramp-agent-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Ramp%20Agent&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Ramp%20Agent&location=Philippines
- Tourism | air_cargo | Cargo Agent | Philippines | Air Cargo Services Officer
  - JobStreet: https://ph.jobstreet.com/cargo-agent-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cargo%20Agent&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cargo%20Agent&location=Philippines
- Tourism | airline_revenue | Revenue Analyst | Philippines | Airline Revenue Management / Pricing Analyst
  - JobStreet: https://ph.jobstreet.com/revenue-analyst-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Revenue%20Analyst&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Revenue%20Analyst&location=Philippines
- Tourism | airline_sales_wfh | Travel Sales Support | Philippines | Airline Sales & Groups Support (work from home)
  - JobStreet: https://ph.jobstreet.com/travel-sales-support-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Sales%20Support&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Sales%20Support&location=Philippines
- Tourism | crewing_docs | Crewing Officer | Philippines | Crewing / Visa Documentation Officer (maritime, airlines)
  - JobStreet: https://ph.jobstreet.com/crewing-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Crewing%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Crewing%20Officer&location=Philippines
- Tourism | visa_consultant | Visa Consultant | Philippines | Visa / Immigration Consultant
  - JobStreet: https://ph.jobstreet.com/visa-consultant-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Visa%20Consultant&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Visa%20Consultant&location=Philippines

## BATCH 5 of 10
- Tourism | ota_partner | Market Manager | Philippines | OTA Partner / Market Manager (Agoda-type)
  - JobStreet: https://ph.jobstreet.com/market-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Market%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Market%20Manager&location=Philippines
- Tourism | spa_therapist | Spa Therapist | Philippines | Spa / Wellness Therapist
  - JobStreet: https://ph.jobstreet.com/spa-therapist-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Spa%20Therapist&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Spa%20Therapist&location=Philippines
- Tourism | spa_manager | Spa Manager | Philippines | Spa / Wellness Manager
  - JobStreet: https://ph.jobstreet.com/spa-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Spa%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Spa%20Manager&location=Philippines
- Tourism | attractions_ops | Theme Park | Philippines | Theme Park / Attractions Operations Supervisor
  - JobStreet: https://ph.jobstreet.com/theme-park-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Theme%20Park&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Theme%20Park&location=Philippines
- Tourism | banquet_manager | Banquet Manager | Philippines | Banquet / Catering Manager
  - JobStreet: https://ph.jobstreet.com/banquet-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Banquet%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Banquet%20Manager&location=Philippines
- Tourism | tour_product | Travel Product | Philippines | Tour Package / Product Developer (travel agency, OTA)
  - JobStreet: https://ph.jobstreet.com/travel-product-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Travel%20Product&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Travel%20Product&location=Philippines
- Tourism | japan_ssw_aviation | Airport Ground Handling | Japan | Japan Airport Ground Handling (SSW aviation)
  - JobStreet: https://ph.jobstreet.com/airport-ground-handling-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Airport%20Ground%20Handling&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Airport%20Ground%20Handling&location=Japan
- Tourism | cruise_waiter | Cruise Waiter | Cruise ship | Cruise Ship Waiter / Bartender (abroad)
  - JobStreet: https://ph.jobstreet.com/cruise-waiter-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cruise%20Waiter&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cruise%20Waiter&location=Worldwide
- Tourism | cruise_steward | Cabin Steward | Cruise ship | Cruise Cabin Steward (abroad)
  - JobStreet: https://ph.jobstreet.com/cabin-steward-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cabin%20Steward&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cabin%20Steward&location=Worldwide
- Tourism | cruise_casino | Cruise Casino Dealer | Cruise ship | Cruise / Casino Dealer & Cashier (abroad)
  - JobStreet: https://ph.jobstreet.com/cruise-casino-dealer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cruise%20Casino%20Dealer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cruise%20Casino%20Dealer&location=Worldwide

## BATCH 6 of 10
- Tourism | cruise_shore | Shore Excursions | Cruise ship | Cruise Shore Excursions / Activities Staff (abroad)
  - JobStreet: https://ph.jobstreet.com/shore-excursions-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Shore%20Excursions&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Shore%20Excursions&location=Worldwide
- Tourism | canada_fss | Food Service Supervisor | Canada | Canada Food Service Supervisor / Cook (LMIA)
  - JobStreet: https://ph.jobstreet.com/food-service-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Food%20Service%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Food%20Service%20Supervisor&location=Canada
- Tourism | gulf_hotel | Hotel | Middle East | Gulf Hotel & Restaurant Staff (Dubai, Qatar, Saudi)
  - JobStreet: https://ph.jobstreet.com/hotel-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hotel&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hotel&location=United%20Arab%20Emirates
- Tourism | macau_resort | Hotel | Macau | Macau Integrated Resort Hotel / F&B Staff
  - JobStreet: https://ph.jobstreet.com/hotel-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Hotel&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Hotel&location=Macau
- Agri | agri_sales_rep | Agribusiness Sales Representative | Philippines | Agribusiness Sales Representative (feeds, seeds, agri-inputs)
  - JobStreet: https://ph.jobstreet.com/agribusiness-sales-representative-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agribusiness%20Sales%20Representative&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agribusiness%20Sales%20Representative&location=Philippines
- Agri | sales_agronomist | Sales Agronomist | Philippines | Sales Agronomist / Field Promoter
  - JobStreet: https://ph.jobstreet.com/sales-agronomist-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Sales%20Agronomist&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Sales%20Agronomist&location=Philippines
- Agri | agri_bd_manager | Agribusiness Sales & Business Development Manager | Philippines | Agribusiness Sales & Business Development Manager
  - JobStreet: https://ph.jobstreet.com/agribusiness-sales-and-business-development-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agribusiness%20Sales%20%26%20Business%20Development%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agribusiness%20Sales%20%26%20Business%20Development%20Manager&location=Philippines
- Agri | farm_supervisor | Farm Supervisor | Philippines | Farm Supervisor / Farm Manager
  - JobStreet: https://ph.jobstreet.com/farm-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Farm%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Farm%20Supervisor&location=Philippines
- Agri | farm_ops_manager | Farm Operations Manager | Philippines | Farm Operations Manager (large commercial farm)
  - JobStreet: https://ph.jobstreet.com/farm-operations-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Farm%20Operations%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Farm%20Operations%20Manager&location=Philippines
- Agri | commodity_buyer | Procurement | Philippines | Procurement / Commodity Buyer (agri & food)
  - JobStreet: https://ph.jobstreet.com/procurement-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Procurement&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Procurement&location=Philippines

## BATCH 7 of 10
- Agri | agri_supply_chain | Agri-Food Supply Chain | Philippines | Agri-Food Supply Chain / Logistics Coordinator
  - JobStreet: https://ph.jobstreet.com/agri-food-supply-chain-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri-Food%20Supply%20Chain&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri-Food%20Supply%20Chain&location=Philippines
- Agri | food_qa | Food Quality Assurance Officer | Philippines | Food Quality Assurance Officer
  - JobStreet: https://ph.jobstreet.com/food-quality-assurance-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Food%20Quality%20Assurance%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Food%20Quality%20Assurance%20Officer&location=Philippines
- Agri | agri_loan_officer | Agri | Philippines | Agri / MSME Loan Officer (rural bank, microfinance)
  - JobStreet: https://ph.jobstreet.com/agri-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri&location=Philippines
- Agri | dti_development | Trade-Industry Development Analyst | Philippines | Trade-Industry Development Analyst / Specialist (DTI, Negosyo Center)
  - JobStreet: https://ph.jobstreet.com/trade-industry-development-analyst-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Trade-Industry%20Development%20Analyst&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Trade-Industry%20Development%20Analyst&location=Philippines
- Agri | coop_officer | Cooperative Development Officer | Philippines | Cooperative Development Officer / Coop Manager
  - JobStreet: https://ph.jobstreet.com/cooperative-development-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cooperative%20Development%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cooperative%20Development%20Officer&location=Philippines
- Agri | da_marketing | Agribusiness & Marketing Assistance Officer | Philippines | Agribusiness & Marketing Assistance Officer (DA)
  - JobStreet: https://ph.jobstreet.com/agribusiness-and-marketing-assistance-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agribusiness%20%26%20Marketing%20Assistance%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agribusiness%20%26%20Marketing%20Assistance%20Officer&location=Philippines
- Agri | agri_project_officer | Agri Development Project Officer | Philippines | Agri Development Project Officer (DA, NGO, donor projects)
  - JobStreet: https://ph.jobstreet.com/agri-development-project-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri%20Development%20Project%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri%20Development%20Project%20Officer&location=Philippines
- Agri | agri_insurance | Agricultural Insurance Officer | Philippines | Agricultural Insurance Officer / Adjuster (PCIC)
  - JobStreet: https://ph.jobstreet.com/agricultural-insurance-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agricultural%20Insurance%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agricultural%20Insurance%20Officer&location=Philippines
- Agri | export_trade | Export Marketing | Philippines | Export Marketing / Agri Trade Officer
  - JobStreet: https://ph.jobstreet.com/export-marketing-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Export%20Marketing&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Export%20Marketing&location=Philippines
- Agri | agri_entrepreneur | Agri-Entrepreneur | Philippines | Agri-Entrepreneur (farm or agri-processing business)
  - JobStreet: https://ph.jobstreet.com/agri-entrepreneur-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri-Entrepreneur&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri-Entrepreneur&location=Philippines

## BATCH 8 of 10
- Agri | agri_ecommerce | Agri-Food E-commerce | Philippines | Agri-Food E-commerce / Online Seller
  - JobStreet: https://ph.jobstreet.com/agri-food-e-commerce-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri-Food%20E-commerce&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri-Food%20E-commerce&location=Philippines
- Agri | msme_consultant | Small Business Consultant | Philippines | Small Business Consultant / MSME Bookkeeper
  - JobStreet: https://ph.jobstreet.com/small-business-consultant-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Small%20Business%20Consultant&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Small%20Business%20Consultant&location=Philippines
- Agri | biz_dev_franchise | Business Development | Philippines | Business Development / Franchise Coordinator
  - JobStreet: https://ph.jobstreet.com/business-development-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Business%20Development&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Business%20Development&location=Philippines
- Agri | store_manager_trainee | Store | Philippines | Store / Branch Manager (retail & food chains)
  - JobStreet: https://ph.jobstreet.com/store-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Store&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Store&location=Philippines
- Agri | livelihood_officer | Livelihood | Philippines | Livelihood / Social Enterprise Officer (NGO)
  - JobStreet: https://ph.jobstreet.com/livelihood-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Livelihood&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Livelihood&location=Philippines
- Agri | value_chain_analyst | Agri Value-Chain | Philippines | Agri Value-Chain / Market Research Analyst
  - JobStreet: https://ph.jobstreet.com/agri-value-chain-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri%20Value-Chain&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri%20Value-Chain&location=Philippines
- Agri | japan_ssw_agri | Japan Farm Worker | Japan | Japan Farm Worker (Specified Skilled Worker, agriculture)
  - JobStreet: https://ph.jobstreet.com/japan-farm-worker-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Japan%20Farm%20Worker&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Japan%20Farm%20Worker&location=Japan
- Agri | dar_arpo | Agrarian Reform Program Officer | Philippines | Agrarian Reform Program Officer (DAR)
  - JobStreet: https://ph.jobstreet.com/agrarian-reform-program-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agrarian%20Reform%20Program%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agrarian%20Reform%20Program%20Officer&location=Philippines
- Agri | feedmill_sup | Feed Mill | Philippines | Feed Mill / Agri-Processing Production Supervisor
  - JobStreet: https://ph.jobstreet.com/feed-mill-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Feed%20Mill&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Feed%20Mill&location=Philippines
- Agri | agrivet_store | Agrivet Store Supervisor | Philippines | Agrivet Store Supervisor / Branch Manager
  - JobStreet: https://ph.jobstreet.com/agrivet-store-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agrivet%20Store%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agrivet%20Store%20Supervisor&location=Philippines

## BATCH 9 of 10
- Agri | nz_dairy | New Zealand Dairy Farm Assistant | New Zealand | New Zealand Dairy Farm Assistant (AEWV)
  - JobStreet: https://ph.jobstreet.com/new-zealand-dairy-farm-assistant-jobs
  - Indeed: https://ph.indeed.com/jobs?q=New%20Zealand%20Dairy%20Farm%20Assistant&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=New%20Zealand%20Dairy%20Farm%20Assistant&location=New%20Zealand
- Agri | nz_herd_manager | NZ | New Zealand | NZ / Australia Herd Manager / Assistant Farm Manager
  - JobStreet: https://ph.jobstreet.com/nz-jobs
  - Indeed: https://ph.indeed.com/jobs?q=NZ&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=NZ&location=New%20Zealand
- Agri | au_farm | Australia Farm Hand | Australia | Australia Farm Hand (visa-sponsored)
  - JobStreet: https://ph.jobstreet.com/australia-farm-hand-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Australia%20Farm%20Hand&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Australia%20Farm%20Hand&location=Australia
- Agri | au_meat | Australia Meat Processing Worker | Australia | Australia Meat Processing Worker (labour agreement)
  - JobStreet: https://ph.jobstreet.com/australia-meat-processing-worker-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Australia%20Meat%20Processing%20Worker&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Australia%20Meat%20Processing%20Worker&location=Australia
- Agri | canada_farm | Canada Farm | Canada | Canada Farm / Greenhouse Worker (TFW)
  - JobStreet: https://ph.jobstreet.com/canada-farm-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Canada%20Farm&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Canada%20Farm&location=Canada
- Agri | korea_eps_agri | Korea Farm | Korea | Korea Farm / Livestock Worker (EPS)
  - JobStreet: https://ph.jobstreet.com/korea-farm-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Korea%20Farm&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Korea%20Farm&location=South%20Korea
- Agri | japan_ssw_foodmfg | Japan Food Factory Worker | Japan | Japan Food Factory Worker (SSW food manufacturing)
  - JobStreet: https://ph.jobstreet.com/japan-food-factory-worker-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Japan%20Food%20Factory%20Worker&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Japan%20Food%20Factory%20Worker&location=Japan
- Agri | contract_growing | Contract Growing | Philippines | Contract Growing / Livestock Production Coordinator
  - JobStreet: https://ph.jobstreet.com/contract-growing-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Contract%20Growing&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Contract%20Growing&location=Philippines
- Agri | cold_chain | Cold Chain | Philippines | Cold Chain / Food Warehouse Supervisor
  - JobStreet: https://ph.jobstreet.com/cold-chain-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Cold%20Chain&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Cold%20Chain&location=Philippines
- Agri | scm_supervisor | Supply Chain Supervisor | Philippines | Supply Chain Supervisor (food & agri)
  - JobStreet: https://ph.jobstreet.com/supply-chain-supervisor-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Supply%20Chain%20Supervisor&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Supply%20Chain%20Supervisor&location=Philippines

## BATCH 10 of 10
- Agri | produce_buyer | Fresh Produce Buyer | Philippines | Fresh Produce Buyer / Supermarket Fresh Supervisor
  - JobStreet: https://ph.jobstreet.com/fresh-produce-buyer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Fresh%20Produce%20Buyer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Fresh%20Produce%20Buyer&location=Philippines
- Agri | dev_bank_lending | Development Bank Agri-Lending Officer | Philippines | Development Bank Agri-Lending Officer (Landbank-type)
  - JobStreet: https://ph.jobstreet.com/development-bank-agri-lending-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Development%20Bank%20Agri-Lending%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Development%20Bank%20Agri-Lending%20Officer&location=Philippines
- Agri | agritech_ops | Agritech Farmer Engagement | Philippines | Agritech Farmer Engagement / Sourcing Officer
  - JobStreet: https://ph.jobstreet.com/agritech-farmer-engagement-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agritech%20Farmer%20Engagement&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agritech%20Farmer%20Engagement&location=Philippines
- Agri | agritech_bd | Agritech Business Development | Philippines | Agritech Business Development / Account Officer
  - JobStreet: https://ph.jobstreet.com/agritech-business-development-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agritech%20Business%20Development&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agritech%20Business%20Development&location=Philippines
- Agri | origination | Commodity Origination | Philippines | Commodity Origination / Grain Trading Coordinator
  - JobStreet: https://ph.jobstreet.com/commodity-origination-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Commodity%20Origination&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Commodity%20Origination&location=Philippines
- Agri | animal_health_sales | Animal Health | Philippines | Animal Health / Vet Pharma Sales Representative
  - JobStreet: https://ph.jobstreet.com/animal-health-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Animal%20Health&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Animal%20Health&location=Philippines
- Agri | specialty_crop | Specialty Crop Processing Officer | Philippines | Specialty Crop Processing Officer (coffee, cacao, coconut, pili)
  - JobStreet: https://ph.jobstreet.com/specialty-crop-processing-officer-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Specialty%20Crop%20Processing%20Officer&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Specialty%20Crop%20Processing%20Officer&location=Philippines
- Agri | fiber_coco_officer | Fiber | Philippines | Fiber / Coconut Development Officer (PhilFIDA, PCA)
  - JobStreet: https://ph.jobstreet.com/fiber-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Fiber&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Fiber&location=Philippines
- Agri | area_sales_mgr | Area Sales Manager | Philippines | Area Sales Manager (feeds, fertilizer, farm machinery)
  - JobStreet: https://ph.jobstreet.com/area-sales-manager-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Area%20Sales%20Manager&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Area%20Sales%20Manager&location=Philippines
- Agri | agri_regulatory | Agri Regulatory | Philippines | Agri Regulatory / Product Registration Officer (FPA, FDA, BAI)
  - JobStreet: https://ph.jobstreet.com/agri-regulatory-jobs
  - Indeed: https://ph.indeed.com/jobs?q=Agri%20Regulatory&l=Philippines
  - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=Agri%20Regulatory&location=Philippines

---

## FINAL (send after batch 10)

Combine every batch's CSV rows into ONE code block with one header line: all 100 roles, in batch order, no duplicates, nothing summarized or dropped. Then list any role_id with BLOCKED cells, and say "ALL 100 ROWS DONE" only if all 100 rows are present.
