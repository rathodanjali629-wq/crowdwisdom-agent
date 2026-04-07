import json
import os
import sys
sys.path.append('.')
from utils.llm import ask_llm

def get_kalshi_markets():
    markets = [
        {'market_id': 'KL001', 'question': 'Will Fed cut interest rates in May 2026?', 'category': 'Finance', 'volume': 880000, 'yes_price': 0.62, 'active': True},
        {'market_id': 'KL002', 'question': 'Will Republicans win Senate majority in 2026?', 'category': 'Politics', 'volume': 750000, 'yes_price': 0.55, 'active': True},
        {'market_id': 'KL003', 'question': 'Will US GDP growth exceed 2% in Q2 2026?', 'category': 'Economics', 'volume': 620000, 'yes_price': 0.48, 'active': True},
        {'market_id': 'KL004', 'question': 'Will Golden State Warriors make playoffs 2026?', 'category': 'NBA', 'volume': 410000, 'yes_price': 0.71, 'active': True},
        {'market_id': 'KL005', 'question': 'Will there be a hurricane in Florida in 2026?', 'category': 'Weather', 'volume': 290000, 'yes_price': 0.38, 'active': True},
        {'market_id': 'KL006', 'question': 'Will Apple release AR glasses in 2026?', 'category': 'Tech', 'volume': 530000, 'yes_price': 0.44, 'active': True}
    ]
    return markets

def run_kalshi_agent():
    print('KALSHI AGENT STARTING...')
    markets = get_kalshi_markets()
    print('Found ' + str(len(markets)) + ' markets')
    os.makedirs('data', exist_ok=True)
    with open('data/kalshi_traders.json', 'w') as f:
        json.dump(markets, f, indent=2)
    print('Saved to data/kalshi_traders.json')
    top = sorted(markets, key=lambda x: float(x.get('volume') or 0), reverse=True)[:3]
    prompt = 'Analyze these Kalshi prediction markets and tell which traders should follow and why: ' + json.dumps(top)
    print('AI Analysis:')
    print(ask_llm(prompt))
    return markets

if __name__ == '__main__':
    run_kalshi_agent()
