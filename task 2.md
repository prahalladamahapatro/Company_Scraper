# TASK 2 — Probiotics Profiling + System Logic

## PART 1 — Probiotics Identification Framework
    1. Product Presence:
    • What to look for: Products explicitly labeled "probiotic", strain names (Lactobacillus, Bifidobacterium, Bacillus coagulans), CFU counts, product formats (capsules, sachets, powder).
    • Why it matters: Shows commercial commitment - probiotics are a real revenue driver, not just marketing buzzwords.

    2. Scientific/R&D Orientation:
    • What to look for: R&D pages, clinical studies/trials, strain stability research, patents, research collaborations.
    • Why it matters: Indicates technical depth - serious players invest in strain development and validation.

    3. Regulatory & Quality Signals:
    • What to look for: GMP/FSSAI/ISO certifications SPECIFIC to probiotics, pharma-grade manufacturing, stability testing certificates.
    • Why it matters: Proves market-ready products that meet regulatory standards for live cultures.

    4. Application Areas:
    • What to look for: Gut health, microbiome, immune support, women's health, infant nutrition, animal feed as primary applications.
    • Why it matters: Shows business focus - distinguishes core probiotics companies from general nutrition players.


## PART 2 — Company Profile: Biogaia (https://www.biogaia.com)
Analyzed pages: Homepage, Products, Science, About, Certifications  
------------------------------------------------------------------------------------------------------------
| Framework Category |                                  Evidence Found                          | Strength |
|--------------------|--------------------------------------------------------------------------|----------|
| Product Presence   | 6+ probiotic products (Protectis drops, tablets), specific strains       |          |
|                    |    (Lactobacillus reuteri DSM 17938, ATCC PTA 6475)                      |  Strong  |
| Scientific Depth   | Dedicated Science section, 200+ clinical studies, patents listed,        |          |
|                    |              strain-specific research                                    |  Strong  |
| Regulatory Signals | GMP manufacturing, pharma-grade, stability data,                         |          |
|                    |                  regulatory approvals (FDA, EFSA)                        |  Strong  |
| Application Areas  | Gut health, colic, infant health - probiotics as 100% focus              |  Strong  |
------------------------------------------------------------------------------------------------------------

What doesn't fit: No animal nutrition products  
What is unclear: Exact CFU counts hidden behind "clinically validated dosage"  
Final classification: Probiotics-focused (probiotics = entire business model)


## PART 3 — Scraper Logic (High-Level)
A. Pages to Target:
- Homepage (hero messaging, main categories)
- Products/Portfolio (strain names, formats)
- Science/R&D/Technology (clinical depth, patents)
- Certifications/Quality/Compliance (GMP/FSSAI)
- Applications/Therapeutic areas (gut health focus)

B. Signals to Extract:
    1. Primary Keywords (weight 1 each):
        [ probiotics, Lactobacillus, Bifidobacterium, Bacillus coagulans, Saccharomyces boulardii,
                CFU, colony forming units, live cultures, gut health, microbiome ]

    2. Structural Signals (weight 2 each):
        [ "probiotics" in product menu/category, dedicated probiotics page, 
                strain-level product details, clinical study mentions ]

    3. Validation Signals (weight 3 each):
        [ GMP/ISO/FSSAI certifications, clinical trials/research papers,
                strain patents, stability testing data ]

C. Scoring / Classification Logic:
    1. Score calculation: Sum weighted signals found across pages.
        • +3: Probiotics as named product category/menu item
        • +3: GMP/pharma-grade certifications found
        • +2: Specific strains named (Lactobacillus, etc.)
        • +2: R&D/clinical content mentioning probiotics
        • +1: CFU counts or product formats (capsules, sachets)
        • +1: Application keywords (gut health, microbiome)
        • -1: Only generic "health" mentions, no strains
        • -2: No probiotic keywords across targeted pages

    2. Classification thresholds:
        • ≥ 8 = Probiotics-focused (core business)
        • 3-7 = Probiotics-adjacent (one of many offerings)
        • ≤ 2 = Not relevant (casual mention or none)
