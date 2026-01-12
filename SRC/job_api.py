
from apify_client import ApifyClient
import os
load_dotenv()
from dotenv import load_dotenv


from apify_client import ApifyClient



def fetch_linkedin_jobs(search_query, location="india", rows=60):
    run_input={
        "title": search_query,
        "location": location,
        "rows": rows
        "proxy":{
            "useApifyProxy": True,
            "apifyProxyGroups": ["RESIDENTIAL"],

        }
    }
    run = apify_client.actor("BHzefuZLZ").call(run_input=run_input) #Actor ID we hot it from apify website  
    jobs= list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs
    
    """Fetch job listings from LinkedIn using Apify."""


    def fetch_naukri_jobs(search_query, location="india", rows=5):
    run_input={
        "Keyword": search_query,
        "maxjobs": location,
        "freshness": "all",
        "SortBy" : "relevance",
        "experience" : "all"

        }
    
    run = apify_client.actor("alpcRV9Y").call(run_input=run_input) #Actor ID we hot it from apify website  
    jobs= list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs
    """Fetch job listings from naukri using Apify."""
    

    