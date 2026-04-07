import json
import os
import sys
import requests
sys.path.append('.')
from dotenv import load_dotenv
load_dotenv()

APIFY_TOKEN = os.getenv('APIFY_API_TOKEN')

def search_with_apify(query):
    url = 'https://api.apify.com/v2/acts/apify~google-search-scraper/run-sync-get-dataset-items'
    params = {'token': APIFY_TOKEN}
    payload = {'queries': query, 'maxPagesPerQuery': 1, 'resultsPerPage': 5}
    try:
        response = requests.post(url, params=params, json=payload, timeout=60)
        data = response.json()
        results = []
        if isinstance(data, list):
            for item in data[:5]:
                results.append({
                    'title': item.get('title', ''),
                    'url': item.get('url', ''),
                    'description': item.get('description', '')
                })
        return results
    except Exception as e:
        print('Error: ' + str(e))
        return []

def run_apify_agent(topic='Bitcoin prediction market 2026'):
    print('APIFY SEARCH AGENT STARTING...')
    print('Topic: ' + topic)
    results = search_with_apify(topic)
    if not results:
        print('Using sample data...')
        results = [
            {'title': 'Bitcoin hits new high in 2026', 'url': 'https://example.com/1', 'description': 'Bitcoin surpassed 100k milestone'},
            {'title': 'Crypto markets surge', 'url': 'https://example.com/2', 'description': 'Polymarket sees record volume'}
        ]
    os.makedirs('data', exist_ok=True)
    with open('data/rag_data.json', 'w') as f:
        json.dump(results, f, indent=2)
    print('Saved ' + str(len(results)) + ' results to data/rag_data.json')
    return results

if __name__ == '__main__':
    run_apify_agent()