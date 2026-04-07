import json
import os
import sys
sys.path.append('.')
from utils.llm import ask_llm

def load_all_markets():
    all_markets = []
    try:
        with open('data/polymarket_traders.json', 'r') as f:
            all_markets += json.load(f)
    except: pass
    try:
        with open('data/kalshi_traders.json', 'r') as f:
            all_markets += json.load(f)
    except: pass
    return all_markets

def map_to_niches(markets):
    niches = {}
    for m in markets:
        cat = m.get('category', 'Unknown')
        if cat not in niches:
            niches[cat] = []
        niches[cat].append(m.get('question', ''))
    return niches

def run_niche_mapper():
    print('NICHE MAPPER AGENT STARTING...')
    markets = load_all_markets()
    print('Total markets loaded: ' + str(len(markets)))
    niches = map_to_niches(markets)
    print('Niches found:')
    for niche, questions in niches.items():
        print('  ' + niche + ': ' + str(len(questions)) + ' markets')
    os.makedirs('data', exist_ok=True)
    with open('data/niches.json', 'w') as f:
        json.dump(niches, f, indent=2)
    print('Saved to data/niches.json')
    prompt = 'These are prediction market niches and their questions: ' + json.dumps(niches) + '. Which niche is most profitable to follow and why?'
    print('AI Analysis:')
    print(ask_llm(prompt))
    return niches

if __name__ == '__main__':
    run_niche_mapper()
