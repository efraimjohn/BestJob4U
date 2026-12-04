# Prompt for Grok (DeepSearch) and Gemini (Deep Research)

Send the PROMPT once, then each BATCH as its own message (4 batches). Run the same thing in both Grok and Gemini, and paste every reply back to Claude.

---

## PROMPT

Use DeepSearch / Deep Research. Take your time and finish the whole batch — do not stop halfway or return a partial or summarized answer. If you run out of room, say exactly which role you stopped at and continue in the next message when I say "continue".

Context: I'm building a free job-search app for Filipino tourism & hospitality graduates (BSTM/BSHM, mostly fresh grads). Each of the app's 54 roles gets buttons that open job searches. I need, for EACH role I send, the best places where that exact role is really hired right now — in the Philippines, or abroad for Filipinos.

The app already links to (still list them for a role if they're the BEST source for it, but focus on finding what's missing): JobStreet, Indeed PH, LinkedIn, Kalibrr, Bossjob, PhilJobNet, Prosple, Glassdoor, Facebook group "PHILIPPINE HOTELIERS JOB HIRINGS", career pages of PAL, Cebu Pacific, AirAsia, Shangri-La, Marriott, Accor, Agoda, Booking.com, Trip.com, Klook, Traveloka; abroad: Bayt, Naukrigulf, GaijinPot, Seek, Job Bank Canada, Royal Caribbean, DMW.

For EVERY role in the batch, do a separate full search:
1. Search the role title and its common PH job-post variants (e.g. "Passenger Service Agent", "PSA", "ground steward").
2. Find where real postings for it appear: job boards, niche boards, employer career pages (hotels, airlines, ground handlers, OTAs, cruise lines, DMW-licensed agencies, LGUs/CSC for government roles), Facebook groups, X accounts.
3. Validate each source: open the official site today; confirm at least one real posting for THIS role from the last 30 days; for agencies abroad, confirm the DMW license. Drop dead, unverified, scammy or paid-wall sources.
4. Give the search URL pattern with KEYWORD as a placeholder, tested by you (or "none" if the site has no search URL).
5. Note the best search keywords for the role (what PH employers actually write in titles), and whether "fresh graduate" / "entry level" posts exist.

Output for each role, exactly this format:

### <role number>. <role title>
Keywords: <3–6 title variants employers use>
Fresh-grad friendly: yes / some / no
| Rank | Source | Type (board / employer / agency / FB group / X / gov) | Official URL | Search URL pattern (KEYWORD) | Proof: posting link + date (≤30 days) | Why |
|---|---|---|---|---|---|---|
(3–8 rows, best first)

At the end of the batch:
- Sources you found but rejected, with the reason.
- Count: roles done / roles in batch.

Rules: no made-up links, no job lists copied from other AI answers, no news articles as sources. If a role has fewer than 3 real sources, say so instead of padding.

---

## FINAL (send after batch 4)

Combine all 4 batches into ONE markdown file, roles 1–54 in order, same format, nothing summarized or dropped. Add a top section "All sources" listing every unique source once (name | type | official URL | search URL pattern | roles it serves). If it doesn't fit in one reply, split it into numbered parts and tell me when it's complete.

---

## BATCH 1 of 4 (roles 1–14)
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

## BATCH 2 of 4 (roles 15–28)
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

## BATCH 3 of 4 (roles 29–41)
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

## BATCH 4 of 4 (roles 42–54)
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
