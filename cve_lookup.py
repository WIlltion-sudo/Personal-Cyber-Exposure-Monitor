import requests

def get_cve_count(keyword):

    try:

        url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={keyword}"

        response = requests.get(
            url,
            timeout=10
        )

        data = response.json()

        return data["totalResults"]

    except:

        return 0
