from agent.bot import create_react_agent_custom
from dotenv import load_dotenv

def main():
    load_dotenv()
    agent=create_react_agent_custom()

    query= "Tell me the weather of Delhi for the today and the events for 2026-11-27"

    res=agent.invoke({"messages":[("user",query)]})

    print("\n Agent response")
    print(res)



if __name__=="__main__":
    main()