# BestJob4U status

Repo: https://github.com/efraimjohn/BestJob4U (main). Clone it first in new chats.

## Current state (2026-12-04)
- Three fields: Computing & IT (161 roles), Tourism & Hospitality (54, 10 abroad routes), Agribusiness & Entrepreneurship (46, 8 abroad routes).
- Four public-facing apps from one page: the combined app (field picker) plus dedicated Tourism, Agri and Tech versions. There is also a private Data dashboard.
- The quiz runs on the first visit only. Return visits open on the top 10, and "Retake quiz" is at the bottom of the results.
- No accounts. Progress is kept in browser storage per app, and save codes (`BJ1…`) move it between devices.
- Opt-in "Send result to the creator" builds a message the person sends themselves. The owner pastes it into the Data dashboard, whose database is owner-only.
- Accuracy (simulation, noise 0.12): Tech top-10 96%; Tourism top-1 100%; Agri top-1 98%.

## Decisions
- Top 10, not 7. Never shorten the name to "BJ4U".
- One field at a time. Cross-field roles are on the roadmap.
- "See all N ranked": option B, a separate full ranked list with search and "Back to my top 10" (mocks/see_all_options.png).
- Dedicated versions: option B, own colour per version (Tourism blue #2563eb, Agri green #15803d, Tech orange #ff4f00).
- No database in public apps: it caused a sign-in pop-up for signed-out visitors.
- Abroad pay is converted at approximate Nov 2026 rates and counted at 60% when ranking.

## Pending
- Combined app + Data page: publish results-first and wording fixes when public sharing is briefly off.

## Decisions (find jobs, 2026-12-04)
- Option A: all site groups shown in the card as equal plain buttons; one "Search all N sites" Google site: search on top.
- AI search: pill button at the bottom, disabled, "coming soon"; no gradient colour yet (Soup: "not that good yet").
- Combined app gets it on its next publish (blocked until public sharing is briefly off).

## Job sources (2026-12-04)
- Tourism catalog lives in src/index.html (T_ROLE / T_EMP / T_SITE). Research inputs: research/sources/ (Grok v1/v2, Gemini batch 1 + 15–54 follow-up). Gemini credits ran out; roles 15–54 were finished with own checks.
- Abroad-only roles: no current postings found (Dec 2026) → licensed agencies + WorkAbroad.ph + DMW check.
- Mynimo and Prosple block automated checks → homepage links. Agri catalog not done yet.

## Browse (Jobs tab), 2026-12-04
- Option A: ranked list, search, All/PH/Abroad/Fresh grad, demand bars. Sort = demandScore() from research data (demand_rank, PH presence, pay). Real posting counts: POSTPONED (2026-12-04). Grok run blocked too (3/10 rows; JobStreet/Indeed bot checks, LinkedIn caps at 1000+). Prompt kept at research/prompts/grok_posting_counts.md. Fallback idea: finer 1–10 demand scores from existing research.
- Tech "Abroad" filter only finds 1 role (tech uses market=Global differently); consider "Remote" for Tech.

## Publish log
| Date | Artifact | Version | From commit | Notes |
|---|---|---|---|---|
| 2026-11-27 | BestJob4U (combined) | 1795750723-1425 | pre-repo | Live. Behind dist/combined: lacks results-first on return visits. Publish when public sharing is briefly off. |
| 2026-11-27 | BestJob4U Data | 1795750518-8638 | pre-repo | Live. Behind dist/data (same pending change). |
| 2026-12-04 | BestJob4U Tourism | 1796353193-e9f0 | pre-repo | = dist/tourism |
| 2026-12-04 | BestJob4U Agri | 1796353195-1c11 | pre-repo | = dist/agri |
| 2026-12-04 | BestJob4U Tech | 1796353196-b301 | pre-repo | = dist/tech |
| 2026-12-04 | BestJob4U Tourism | 1796354271-60d8 | (this commit) | Wording fixes: no confidence %, "in the Philippines and abroad", clearer Why line |
| 2026-12-04 | BestJob4U Agri | 1796354273-1282 | (this commit) | Same wording fixes |
| 2026-12-04 | BestJob4U Tech | 1796354275-25d5 | (this commit) | Same wording fixes |
| 2026-12-04 | BestJob4U Tourism | 1796354387-820d | (this commit) | See all 54 ranked + search |
| 2026-12-04 | BestJob4U Agri | 1796354388-56c1 | (this commit) | See all 46 ranked + search |
| 2026-12-04 | BestJob4U Tech | 1796354390-a087 | (this commit) | See all 161 ranked + search |
| 2026-12-04 | BestJob4U Tourism | 1796355332-6529 | 30d02cc | Find jobs: Search all (Google) + PH / employers / abroad site groups, DMW note, AI search pill "coming soon" |
| 2026-12-04 | BestJob4U Agri | 1796355334-9495 | 30d02cc | Same find-jobs section |
| 2026-12-04 | BestJob4U Tech | 1796355335-4d72 | 30d02cc | Same find-jobs section (Soup's Quest source list for abroad) |
| 2026-12-04 | BestJob4U Tourism | 1796375787-0e19 | c75a07c | Per-role sources: search keywords, OnlineJobs/Mynimo/Prosple/Talent/FB hoteliers, employer pages, DMW-licensed agencies, start-a-business path |
| 2026-12-04 | BestJob4U Agri | 1796375789-2e13 | c75a07c | Shared page only (WorkAbroad.ph in abroad group) |
| 2026-12-04 | BestJob4U Tech | 1796375790-9440 | c75a07c | Shared page only |
| 2026-12-04 | BestJob4U Tourism | 1796376300-1b57 | bb63802 | "Jobs" tab: browse all 54 by demand (option A) |
| 2026-12-04 | BestJob4U Agri | 1796376302-8a6d | bb63802 | Same Jobs tab (46) |
| 2026-12-04 | BestJob4U Tech | 1796376304-f962 | bb63802 | Same Jobs tab (161) |
| 2026-12-04 | BestJob4U Tourism | 1796376925-4f95 | 6bbaf65 | Header fix (logo clipped at 360–390px) |
| 2026-12-04 | BestJob4U Agri | 1796376926-bdca | 6bbaf65 | Header fix |
| 2026-12-04 | BestJob4U Tech | 1796376928-6d9b | 6bbaf65 | Header fix |
| 2026-12-04 | Tourism single file (sent, not published) | dist/single/BestJob4U-Tourism.html | 6bbaf65 | Offline HTML + guide JPEG for Soup's sister |
| 2026-12-04 | BestJob4U v2 mocks (canvas) | 1796352828-a47a | pre-repo | = mocks/canvas |

## Artifact slugs
- combined `5e0635f4-f90e-4987-aa57-7d103d789e0d` · data `0253ef8d-c548-4bb2-9594-d5acdee8ab97`
- tourism `95209796-ec53-4515-97bb-ed4498018202` · agri `6fdd2b0e-0c0e-4804-b87b-ae09385b2357` · tech `679a0172-3a61-4083-9e4e-baedee00bd9e`
- mocks canvas `3971e7c1-ccdc-4dc4-9a36-cd247b533fc6`
