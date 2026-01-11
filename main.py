import os
import sys
from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent

def main():
    # Check for API Key
    if "GOOGLE_API_KEY" not in os.environ:
        print("Error: GOOGLE_API_KEY environment variable is not set.")
        print("Please export it: export GOOGLE_API_KEY='your_key_here'")
        sys.exit(1)

    print("Initializing News Agent...")

    # 1. Initialize the LLM (Gemini)
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.7)

    # 2. Define Tools
    search_tool = DuckDuckGoSearchRun()
    tools = [search_tool]

    # 3. Create the Agent (LangGraph)
    # create_react_agent returns a CompiledGraph which acts as the executor
    agent_executor = create_agent(llm, tools)

    print("Agent ready! Ask about today's news (type 'exit' to quit).")

    # 4. Chat Loop
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            
            # LangGraph expects {"messages": ...}
            # The input can be a simple list of tuples or Message objects
            response = agent_executor.invoke({"messages": [("user", user_input)]})
            
            # Response is the state, containing 'messages'
            # The last message is the AI response
            print(f"Agent: {response['messages'][-1].content}")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()