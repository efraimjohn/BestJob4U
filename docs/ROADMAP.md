# Tech Career Matcher — build notes

## Pages to build (Phase 5)
- Quiz, Results (filters + tags), About (system, sources, algorithms, frameworks), **Future Improvements**

## Future Improvements (content for that page — now the "Roadmap" page)
0a. **Fields v1 (building next):** single field selection: Tech & IT, Tourism & Hospitality, Agriculture & Agribusiness. First-load picker + Settings (gear) + field chip on start.
0b. **Cross-field roles (roadmap):** multi-field selection and "Mixed" roles (AgriTech dev, farm data analyst, agri e-commerce, travel-tech).
0. **More fields and any country** (user request, v2): tech-adjacent + non-tech career catalogs; country selector for pay/demand/openings.
1. **Learned weights.** Today the job trait weights are hand-set from O*NET, SFIA, roadmap.sh and job postings — an expert system / content-based recommender (one linear layer, no hidden layers, fully explainable). With opt-in data from takers (answers + which role they took + satisfaction 6–12 months later), the weights could be fitted instead: logistic regression / factorization first, then a small neural net if data allows. IRT item parameters could be calibrated the same way.

## AI job search (button shows "coming soon")
- Idea: sister makes her own Claude account and her own copy of the app, so its search button wakes Claude in her account (like Soup's Quest). Untested: does a copy keep the wake-up feature? Test with her account first.
- Fallback: host outside Claude with a paid search API (cost per search).
