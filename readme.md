# Company Profile Scraper

## TASK 1: Scraper Execution
## Installation
pip install requests beautifulsoup4

## How to run
python scraper.py https://www.zoho.com

## Dependencies
- Python 3.8+
- requests
- beautifulsoup4

## Sample Output
{'business_summary': {'primary_offerings': [],
                      'target_segments': [],
                      'what_they_do': None},
 'contact_location': {'addresses': [],
                      'contact_page_url': 'https://www.zoho.com/contact',
                      'emails': ['upgrade@zohocorp.com',
                                 'renewal@zohocorp.com',
                                 'julie.watson@eu.zohocorp.com',
                                 'sales@zoho.jp',
                                 'sales@zohocorp.com',
                                 'peterbalaji@zohocorp.com',
                                 'privacy@zohocorp.com',
                                 'nanya@zohocorp.com',
                                 'pr@zohocorp.com',
                                 'press@zohocorp.com',
                                 'cn-sales@zohocorp.com',
                                 'abuse@zohocorp.com',
                                 'tetsuhiro.iwami@zohocorp.com',
                                 'mengxue.li@zohocorp.com',
                                 'jessica.loo@zohocorp.com',
                                 'slo@zohocorp.com',
                                 'cancellation@zohocorp.com',
                                 'alejandro.g@zohocorp.com'],
                      'phones': []},
 'evidence': {'key_pages': {'about': None,
                            'careers': 'https://www.zoho.com/careers',
                            'contact': 'https://www.zoho.com/contact',
                            'home': 'https://www.zoho.com',
                            'industries': None,
                            'pricing': None,
                            'products': None,
                            'solutions': None},
              'social_links': {'facebook': 'https://www.facebook.com/careersatzoho',
                               'instagram': 'https://www.instagram.com/careers_at_zoho/',
                               'linkedin': None,
                               'twitter': None,
                               'youtube': None}},
 'identity': {'company_name': 'Zoho | Cloud Software Suite for Businesses',
              'tagline': "Your life's work, powered by our life's work",
              'website_url': 'https://www.zoho.com'},
 'metadata': {'errors': ['Failed to fetch https://www.zoho.com/about',
                         'Failed to fetch https://www.zoho.com/products',
                         'Failed to fetch https://www.zoho.com/solutions',
                         'Failed to fetch https://www.zoho.com/industries',
                         'Failed to fetch https://www.zoho.com/pricing'],
              'pages_visited': ['https://www.zoho.com',
                                'https://www.zoho.com/careers',
                                'https://www.zoho.com/contact'],
              'timestamp': '2025-12-24T00:19:28.654784'},
 'team_hiring': {'careers_page_url': 'https://www.zoho.com/careers',
                 'roles_departments': []}}



## TASK 2: Probiotics Profiling
See `task2.md` for probiotics profiling framework.