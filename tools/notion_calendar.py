import requests
import os
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()


@tool
def get_calendar_events(date:str)->dict:
    """This tool will get the calendar event for the specific date (YYYY-MM-DD)"""
    api_key=os.getenv('NOTION_API_KEY')
    cal_id=os.getenv('NOTION_CALENDAR_DB_ID')

    if not api_key or not cal_id:
        return {"error":"API Keys not set"}

    headers = {
                "Authorization": f"Bearer {api_key}",      # space added
                "Content-Type": "application/json",
                "Notion-Version": "2022-06-28",            # changed
            }

    url = f"https://api.notion.com/v1/databases/{cal_id}/query"

    payload={
        "filter":{
            "property":"Date",
            "date":{
                "equals":date
            }
        }
    }


    try :
        response=requests.post(url,headers=headers,json=payload)
        response.raise_for_status()
        data=response.json()
        print(data)
        events=[]

        for page in data.get("results",[]):
            props=page.get("properties",[])
            event_title_list=props.get("Event",{}).get("title",[])
            event_name=event_title_list[0].get("text",{}).get("content","")if event_title_list else "Untitled event"

            time_list=props.get("Time",{}).get("rich_text",[])
            event_time=time_list[0].get("text",{}).get("content","") if time_list else "All Day"

            events.append(
                {"event":event_name,
                 "time":event_time}
            )

            return {"events":events,"date":date}
            


    except Exception as e :
        return f"Error -  str(e)"




@tool
def add_calendar_event(date:str,time:str,event:str)->str:
    """ This tool will be use to add calendar event in the notion. You have to provide date in (YYYY-MM-DD), time in (HH:MM)
     ,event(description)
       """

    api_key=os.getenv('NOTION_API_KEY')
    cal_id=os.getenv('NOTION_CALENDAR_DB_ID')
      
    if not api_key or not cal_id:
          return {"error":"API Keys not set"}
      
    headers = {
                      "Authorization": f"Bearer {api_key}",      # space added
                      "Content-Type": "application/json",
                      "Notion-Version": "2022-06-28",            # changed
                  }

    url = f"https://api.notion.com/v1/pages/"

    start_datetime=f"{date}T{time}:00" if time else date

    payload={
         "parent":{"database_id":cal_id},
         "properties":{
              "Event":{
                   "title":[{"text":{"content":event}}]
              },
              "Date":{
                   "date":{"start":start_datetime}
              }
         }
    }
    try:
          response=requests.post(url,headers=headers,json=payload)
          response.raise_for_status()
          return f"Added Event : {event} at {time} on {date}"




    except Exception as e:
            return f"Error ->{str(e)}"     

         



    

