import sys
sys.path.append('.')

from agents.polymarket import run_polymarket_agent
from agents.kalshi import run_kalshi_agent
from agents.niche_mapper import run_niche_mapper
from agents.apify_search import run_apify_agent
from agents.chat import run_chat_agent

def main():
    print('='*50)
    print('CROWDWISDOM TRADING AI AGENT SYSTEM')
    print('='*50)

    print('\n[1/5] Running Polymarket Agent...')
    run_polymarket_agent()

    print('\n[2/5] Running Kalshi Agent...')
    run_kalshi_agent()

    print('\n[3/5] Running Niche Mapper...')
    run_niche_mapper()

    print('\n[4/5] Running Apify Search Agent...')
    run_apify_agent()

    print('\n[5/5] Starting Chat Agent...')
    run_chat_agent()

if __name__ == '__main__':
    main()