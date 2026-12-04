# Gemini Deep Research prompt (v2)

How to run: turn on Deep Research. Send the PROMPT + BATCH 1 as one message. When the report is done, send "Next: BATCH 2" + the batch 2 list in the same chat (Deep Research runs again), and so on. After batch 4, send the FINAL message. Export the final report to Google Docs → download as .md or .docx and send it to Claude.

---

## PROMPT (send with BATCH 1)

Deep Research task. Be exhaustive and finish every role in the batch. Do not summarize, merge or skip roles. If a role has little to find, say so in that role's section — never drop the section.

Context: I'm building a free job-search app for Filipino tourism & hospitality graduates (BSTM/BSHM, mostly fresh grads). Each role in the app gets buttons that open job searches. For EACH role in this batch I need the best places where that exact role is really being hired now — in the Philippines, or abroad for Filipinos.

Already in the app (don't spend rows on these unless they're clearly the #1 source): JobStreet, Indeed PH, LinkedIn, Kalibrr, Bossjob, PhilJobNet, Prosple, Glassdoor, CSC Career portal.
Already found by another AI but NOT yet verified (verify them if relevant, and look for others): WorkAbroad.ph, OnlineJobs.ph, Mynimo, "Aviation Careers Philippines" Facebook page, "PHILIPPINE HOTELIERS JOB HIRINGS" Facebook group, Orbit Teleservices, Cloudstaff, Eastvantage, Metacom, Amex GBT, WNS, 1Aviation, MacroAsia, PAL Express, Winford, Magsaysay, CF Sharp, PTC, ABBA Personnel Services.

Hard rules (an answer that breaks these is unusable):
1. Use ONLY my roles, with my exact numbers and titles, in my order. No renaming, merging, adding or skipping.
2. Research each role separately. No "same as above" or consolidated sections.
3. Each source row needs a real posting link for THAT role plus its posted date (within the last 30 days, today is early December 2026). No link + date → leave the row out.
4. At least 2 rows per role must be sources other than JobStreet, LinkedIn and Indeed: employer career pages (give the exact careers URL, not "brand sites"), ground handlers, hotel groups, travel BPOs, niche boards, Facebook groups/pages by exact name and URL, X accounts. If you can't find any, write "No extra source found" and list what you searched.
5. Overseas agencies: exact agency name + DMW license number and status as shown on dmw.gov.ph. A generic "DMW-licensed agencies" row is not allowed.
6. Search URLs: give the site's search URL with KEYWORD as a placeholder, and show one tested example with a real keyword. If the site has no search URL, write "none".
7. Self-employed roles (e.g. Tourism Entrepreneur, Wedding Planner own business): don't invent job postings. Give the official start-up path instead (DOT accreditation, DTI/BNRS registration, LGU permits, DOT/TPB programs, grants or loans), with official URLs.
8. No news articles, blogs or other AI answers as sources. No job lists copied from aggregators.

Output for each role, exactly:

### <number>. <exact title from my list>
Keywords: <3–6 title variants PH employers actually use>
Fresh-grad friendly: yes / some / no
| Rank | Source | Type (board / employer / agency / FB / X / gov) | Official URL | Search URL pattern + tested example | Proof: posting link + date | Why |
(3–8 rows, best first)

End of each batch: "Batch X done: N/N roles", then a "Rejected" list (source + reason).

BATCH 1 (roles 1–14):
1. Travel Consultant / Travel Agent [PH]
2. Travel Sales Coordinator (global / luxury clients) [PH]
3. Remote Travel Sales Specialist (foreign agencies) [PH]
4. Corporate Travel Administrator [PH]
5. Tour Coordinator / Tour Operator Staff [PH]
6. Tour Guide (DOT-accredited) [PH]
7. Flight Attendant / Cabin Crew [PH]
8. Airport Ground Staff / Passenger Service Agent [PH]
9. Airline Reservations / Ticketing Agent [PH]
10. Travel Customer Support (OTA / cruise line contact center) [PH]
11. Events / MICE Coordinator [PH]
12. Events & Wedding Planner (own business) [PH]
13. Tourism Operations Officer (LGU / DOT) [PH]
14. Destination / Tourism Marketing Specialist [PH]

---

## Next: BATCH 2 (roles 15–28) — same rules and format
15. Hotel Front Office / Guest Services Agent [PH]
16. Guest Relations Officer [PH]
17. Hotel / Resort Sales & Marketing Executive [PH]
18. Hotel Reservations / Revenue Analyst [PH]
19. Restaurant / F&B Supervisor (management trainee path) [PH]
20. Cook / Chef (hotel, resort, restaurant) [PH]
21. Housekeeping Supervisor [PH]
22. Hotel / Resort Operations Manager [PH]
23. Cruise Ship Guest Services (abroad) [abroad: Cruise ship]
24. Japan Hotel Worker (Specified Skilled Worker, accommodation) [abroad: Japan]
25. Tourism / Hospitality Instructor [PH]
26. Tourism Entrepreneur (tour agency, homestay, surf camp) [PH]
27. Ecotourism / Protected Area Tourism Officer [PH]
28. Casino / Integrated Resort Host (VIP services) [PH]

## Next: BATCH 3 (roles 29–41) — same rules and format
29. Concierge (hotel, residences) [PH]
30. Duty Manager / Front Office Manager [PH]
31. Restaurant / F&B Outlet Manager [PH]
32. MICE / Events Sales Manager [PH]
33. Flight Dispatcher / Flight Operations Officer [PH]
34. Airline Crew Scheduler / Crew Control [PH]
35. Ramp / Load Control Agent [PH]
36. Air Cargo Services Officer [PH]
37. Airline Revenue Management / Pricing Analyst [PH]
38. Airline Sales & Groups Support (work from home) [PH]
39. Crewing / Visa Documentation Officer (maritime, airlines) [PH]
40. Visa / Immigration Consultant [PH]
41. OTA Partner / Market Manager (Agoda-type) [PH]

## Next: BATCH 4 (roles 42–54) — same rules and format
42. Spa / Wellness Therapist [PH]
43. Spa / Wellness Manager [PH]
44. Theme Park / Attractions Operations Supervisor [PH]
45. Banquet / Catering Manager [PH]
46. Tour Package / Product Developer (travel agency, OTA) [PH]
47. Japan Airport Ground Handling (SSW aviation) [abroad: Japan]
48. Cruise Ship Waiter / Bartender (abroad) [abroad: Cruise ship]
49. Cruise Cabin Steward (abroad) [abroad: Cruise ship]
50. Cruise / Casino Dealer & Cashier (abroad) [abroad: Cruise ship]
51. Cruise Shore Excursions / Activities Staff (abroad) [abroad: Cruise ship]
52. Canada Food Service Supervisor / Cook (LMIA) [abroad: Canada]
53. Gulf Hotel & Restaurant Staff (Dubai, Qatar, Saudi) [abroad: Middle East]
54. Macau Integrated Resort Hotel / F&B Staff [abroad: Macau]

---

## FINAL (send after batch 4)

Combine all 4 batch reports into ONE document: roles 1–54 in order, exactly as researched, nothing summarized or dropped. Put an "All sources" table at the top (name | type | official URL | search URL pattern | role numbers), then a "Rejected" list with reasons. If a role's section is missing or thin in the batch reports, research it again now instead of padding.
