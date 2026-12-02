from agent.bot import create_react_agent_custom
from dotenv import load_dotenv

def main():
    load_dotenv()
    agent=create_react_agent_custom()

    query= "Add an event for 2026-12-01 at 9 am for gym. If gurugram's weather today is less than 20, then add the event name as bring warm clothes"

    res=agent.invoke({"messages":[("user",query)]})

    print("\n Agent responsed ")
    print(res)



if __name__=="__main__":
    main()