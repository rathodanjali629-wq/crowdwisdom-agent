import json
import os
import sys
sys.path.append('.')
from utils.llm import ask_llm

def get_polymarket_markets():
    markets = [
        {'condition_id': 'PM001', 'question': 'Will Bitcoin exceed 100k by end of 2025?', 'category': 'Crypto', 'volume': 950000, 'active': True},
        {'condition_id': 'PM002', 'question': 'Will Democrats win 2026 US midterms?', 'category': 'Politics', 'volume': 820000, 'active': True},
        {'condition_id': 'PM003', 'question': 'Will Lakers win NBA Championship 2025?', 'category': 'NBA', 'volume': 670000, 'active': True},
        {'condition_id': 'PM004', 'question': 'Will it snow in New York in December 2025?', 'category': 'Weather', 'volume': 340000, 'active': True},
        {'condition_id': 'PM005', 'question': 'Will Tesla stock reach 400 by Q3 2025?', 'category': 'Finance', 'volume': 510000, 'active': True},
        {'condition_id': 'PM006', 'question': 'Will India win ICC World Cup 2026?', 'category': 'Sports', 'volume': 430000, 'active': True}
    ]
    return markets

def run_polymarket_agent():
    print('POLYMARKET AGENT STARTING...')
    markets = get_polymarket_markets()
    print('Found ' + str(len(markets)) + ' markets')
    os.makedirs('data', exist_ok=True)
    with open('data/polymarket_traders.json', 'w') as f:
        json.dump(markets, f, indent=2)
    print('Saved to data/polymarket_traders.json')
    top = sorted(markets, key=lambda x: float(x.get('volume') or 0), reverse=True)[:3]
    prompt = 'Analyze these prediction markets and tell which are most active and worth following: ' + json.dumps(top)
    print('AI Analysis:')
    print(ask_llm(prompt))
    return markets

if __name__ == '__main__':
    run_polymarket_agent()
