# pylint: disable=import-error  # to suppress the pylint unnecessary warnings
#standard import "datetime.datetime" should be placed before third party imports "requests", "bs4.BeautifulSoup"
from datetime import datetime
import re
import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore

company_data = {
    "identity": {
        "company_name": None,
        "website_url": None,
        "tagline": None
    },

    "business_summary": {
        "what_they_do": None,
        "primary_offerings": [],
        "target_segments": []
    },

    "evidence": {
        "key_pages": {
            "about": None,
            "products": None,
            "solutions": None,
            "industries": None,
            "pricing": None,
            "careers": None,
            "contact": None
        },
        "social_links": {
            "linkedin": None,
            "twitter": None,
            "youtube": None,
            "instagram": None,
            "facebook": None
        }
    },

    "contact_location": {
        "emails": [],
        "phones": [],
        "addresses": [],
        "contact_page_url": None
    },

    "team_hiring": {
        "careers_page_url": None,
        "roles_departments": []
    },

    "metadata": {
        "timestamp": None,
        "pages_visited": [],
        "errors": []
    }
}

def fetch_page(url):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.text
        else:
            return None
    except Exception as e:
        return None
    

def scrape_company(url):
    company_data["identity"]["website_url"] = url
    company_data["metadata"]["timestamp"] = datetime.now().isoformat()

    # Pages present in the Website
    page_map = {
        "home" : "",
        "about": "/about",
        "products": "/products",
        "solutions": "/solutions",
        "industries": "/industries",
        "pricing": "/pricing",
        "careers": "/careers",
        "contact": "/contact"
    }

    for page_name, path in page_map.items():
        full_url = url.rstrip("/") + path
        html = fetch_page(full_url)

        if not html:
            company_data["metadata"]["errors"].append( f"Failed to fetch {full_url}" )

        else:
            company_data["metadata"]["pages_visited"].append(full_url)
            company_data["evidence"]["key_pages"][page_name] = full_url

            # Fetch the CONTACT page and CAREER page URL
            if page_name == "contact":
                company_data["contact_location"]["contact_page_url"] = full_url

            if page_name == "careers":
                company_data["team_hiring"]["careers_page_url"] = full_url
            
        
            ### Extract the Company name
            soup = BeautifulSoup(html, "html.parser")
        
            if not company_data["identity"]["company_name"]:
                if soup.title and soup.title.text.strip():
                    company_data["identity"]["company_name"] = soup.title.text.strip()
            

            ### Extract the Social media links
            links = soup.find_all("a", href=True)

            for link in links:
                href = link["href"].lower()

                if "linkedin.com" in href:
                    company_data["evidence"]["social_links"]["linkedin"] = href
                elif "twitter.com" in href or "x.com" in href:
                    company_data["evidence"]["social_links"]["twitter"] = href
                elif "youtube.com" in href:
                    company_data["evidence"]["social_links"]["youtube"] = href
                elif "instagram.com" in href:
                    company_data["evidence"]["social_links"]["instagram"] = href
                elif "facebook.com" in href:
                    company_data["evidence"]["social_links"]["facebook"] = href

        
            ### Extract the Contact Information
            text = soup.get_text(separator=" ")

            emails = re.findall( r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text )
            company_data["contact_location"]["emails"].extend(emails)

            phones = re.findall( r"\+?[0-9][0-9()\s\-\.]{6,20}[0-9]", text )
            if len(phones) < 10:
                company_data["contact_location"]["phones"].extend(phones)

        
            ### Extract tagline (ONLY from homepage)
            if path == "" and not company_data["identity"]["tagline"]:
                h1 = soup.find("h1")
                if h1 and h1.text.strip():
                    company_data["identity"]["tagline"] = h1.text.strip()

        
            ### Extract "what they do" from About page
            if page_name == "about" and not company_data["business_summary"]["what_they_do"]:
                paragraphs = soup.find_all("p")
                collected_text = []

                for p in paragraphs:
                    text = p.text.strip()
                    if len(text) > 80:  # avoid tiny junk lines
                        collected_text.append(text)
                    
                    if len(collected_text) >= 2:    # Maximum 2 Paragraphs
                        break
                
                if collected_text:
                    company_data["business_summary"]["what_they_do"] = " ".join(collected_text)


            ### Extract primary offerings from Products / Solutions pages
            if page_name in ["products", "solutions"]:
                headings = soup.find_all(["h2", "h3"])

                for h in headings:
                    text = h.text.strip()
                    if 3 < len(text) < 60:
                        company_data["business_summary"]["primary_offerings"].append(text)


            ### Extract target segments from Industries page
            if page_name == "industries":
                items = soup.find_all(["h2", "h3", "li"])

                for item in items:
                    text = item.text.strip()
                    if 3 < len(text) < 50:
                        company_data["business_summary"]["target_segments"].append(text)

    # ---- Cleanup & Delete the duplicate values ----
    company_data["contact_location"]["emails"] = list( set(company_data["contact_location"]["emails"]))
    company_data["contact_location"]["phones"] = list( set(company_data["contact_location"]["phones"]))
    company_data["business_summary"]["primary_offerings"] = list( set(company_data["business_summary"]["primary_offerings"]))
    company_data["business_summary"]["target_segments"] = list( set(company_data["business_summary"]["target_segments"]))


if __name__ == "__main__":
    website = input("Enter company website URL: ").strip()
    scrape_company(website)

    from pprint import pprint
    pprint(company_data)