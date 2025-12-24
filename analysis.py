# pylint: disable=import-error

PHARMA_KEYWORDS = [
    "pharma", "pharmaceutical", "life sciences", "drug",
    "clinical", "biotech", "healthcare"
]

TECH_KEYWORDS = [ "software", "platform", "cloud", "ai", "analytics", "data" ]

def analyze_company(company_data):

    company_check = {
        "company_type": "",
        "industry_verticals": [],
        "pharma_relevance": {
            "is_relevant": False,
            "reason": ""
        },
        "value_proposition": "",
        "target_customers": [],
        "confidence_level": "Low"
    }

    if not any([ company_data["business_summary"]["what_they_do"],
                 company_data["business_summary"]["primary_offerings"],
                 company_data["business_summary"]["target_segments"] ]):
        company_check["pharma_relevance"]["reason"] = "Insufficient business information"
        company_check["confidence_level"] = "Low"
        company_check["company_type"] = "Unknown"
        
        return company_check


    ### If the company data is available, then only check for the details
    text_blob = " ".join(filter(None, [
        company_data["business_summary"]["what_they_do"],
        " ".join(company_data["business_summary"]["primary_offerings"]),
        " ".join(company_data["business_summary"]["target_segments"])
    ])).lower()

    # Detect pharma relevance
    pharma_hits = [k for k in PHARMA_KEYWORDS if k in text_blob]

    if pharma_hits:
        company_check["pharma_relevance"]["is_relevant"] = True
        company_check["pharma_relevance"]["reason"] = (
            f"Mentions pharma-related terms: {', '.join(pharma_hits)}"
        )
        company_check["confidence_level"] = "High"
        company_check["industry_verticals"].append("Pharma / Healthcare")

    # Detect company type
    if any(k in text_blob for k in TECH_KEYWORDS):
        company_check["company_type"] = "Technology / SaaS"
    elif company_check["pharma_relevance"]["is_relevant"]:
        company_check["company_type"] = "Pharma / Life Sciences"
    else:
        company_check["company_type"] = "General Services"

    # Value proposition
    if company_data["business_summary"]["what_they_do"]:
        company_check["value_proposition"] = company_data["business_summary"]["what_they_do"]

    # Target customers
    company_check["target_customers"] = company_data["business_summary"]["target_segments"]

    return company_check

