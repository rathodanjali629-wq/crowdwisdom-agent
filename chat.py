import json
import os
import sys
sys.path.append('.')
from utils.llm import ask_llm

def load_all_data():
    data = {}
    files = {
        'polymarket': 'data/polymarket_traders.json',
        'kalshi': 'data/kalshi_traders.json',
        'niches': 'data/niches.json',
        'rag': 'data/rag_data.json'
    }
    for key, path in files.items():
        try:
            with open(path, 'r') as f:
                data[key] = json.load(f)
        except:
            data[key] = []
    return data

def chat(user_question, data):
    context = json.dumps(data, indent=2)
    prompt = f"""
You are a prediction market expert assistant.
You have access to the following market data:
{context}

User question: {user_question}

Give a clear, helpful answer based on the data above.
"""
    return ask_llm(prompt)

def run_chat_agent():
    print('CHAT AGENT STARTING...')
    print('Loading all market data...')
    data = load_all_data()
    print('Data loaded! You can now ask questions.')
    print('Type "exit" to quit.\n')

    # Learning loop tracker
    session_log = []

    while True:
        question = input('You: ')
        if question.lower() == 'exit':
            print('Saving session log...')
            os.makedirs('data', exist_ok=True)
            with open('data/session_log.json', 'w') as f:
                json.dump(session_log, f, indent=2)
            print('Session saved. Goodbye!')
            break

        print('AI thinking...')
        answer = chat(question, data)
        print('AI: ' + answer + '\n')

        # Closed learning loop - save Q&A
        session_log.append({
            'question': question,
            'answer': answer
        })

if __name__ == '__main__':
    run_chat_agent()