# NewsPulse

Conversational AI agent for current news queries. Uses LangChain with Google Gemini and DuckDuckGo search.

## Stack

- **Framework**: LangChain + LangGraph
- **LLM**: Google Gemini (gemini-1.5-flash)
- **Search**: DuckDuckGo
- **Runtime**: Python 3.10+

## Architecture

```
User Input -> LangGraph Agent -> DuckDuckGo Search -> Gemini LLM -> Response
```

The agent decides when to search based on query content, fetches results, and synthesizes responses.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create `.env`:
```
GOOGLE_API_KEY=your_api_key
```

## Usage

```bash
python main.py
```

```
You: What's happening in tech news today?
Agent: [searches and responds]

You: exit
```

## Dependencies

- langchain
- langchain-google-genai
- langchain-community
- duckduckgo-search
- python-dotenv

## Project Structure

```
newspulse/
├── main.py           # Entry point
├── requirements.txt  # Dependencies
└── .env              # API key (not committed)
```

## License

MIT
