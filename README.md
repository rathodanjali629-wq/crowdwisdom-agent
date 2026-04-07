# CrowdWisdom Trading AI Agent System

An AI-powered multi-agent system for analyzing prediction markets (Polymarket & Kalshi) to identify consistent traders and help users decide which traders to copy.

## Features
- Polymarket Agent - Fetches and analyzes active markets from Polymarket
- Kalshi Agent - Fetches and analyzes active markets from Kalshi
- Niche Mapper Agent - Maps markets into niches (NBA, Politics, Weather, Finance)
- Apify Search Agent - Enriches RAG data using web search via Apify
- Chat Agent - Interactive chat to discuss which trader to copy
- Closed Learning Loop - Saves all Q&A sessions for continuous improvement

## Setup

### 1. Clone the repository
git clone https://github.com/rathodanjali629-wq/crowdwisdom-agent

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install requests python-dotenv openai apify-client

### 4. Create .env file
OPENROUTER_API_KEY=your_openrouter_key_here
APIFY_API_TOKEN=your_apify_token_here

### 5. Run the system
python main.py

## Project Structure
- agents/polymarket.py - Polymarket market analyzer
- agents/kalshi.py - Kalshi market analyzer
- agents/niche_mapper.py - Niche categorization agent
- agents/apify_search.py - Web search and RAG enrichment
- agents/chat.py - Interactive chat agent
- utils/llm.py - OpenRouter LLM helper
- main.py - Main entry point

## Sample Output
CROWDWISDOM TRADING AI AGENT SYSTEM
[1/5] Running Polymarket Agent... Found 6 markets
[2/5] Running Kalshi Agent... Found 6 markets
[3/5] Running Niche Mapper... 12 markets mapped into 8 niches
[4/5] Running Apify Search Agent... Saved results to rag_data.json
[5/5] Starting Chat Agent... Ready for questions!

## Tech Stack
- Python 3.x
- OpenRouter API (Free LLM)
- Apify (Web Scraping)
- Polymarket CLOB API
- Kalshi API

## Tokens Used
- APIFY Token: apify_api_ees6sEEOu6Dpc3hdOYFxBViRL2GLde0ZqtlL

## Author
Anjali Rathod
- Email: rathodanjali629@gmail.com
- LinkedIn: linkedin.com/in/anjalirathod48
- GitHub: github.com/rathodanjali629-wq
