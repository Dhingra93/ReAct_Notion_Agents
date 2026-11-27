import requests
import os
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

@tool
def get_notes()-> list :
    """" Get all pending notes from Notion """
    api_key=os.getenv('NOTION_API_KEY')
    db_id=os.getenv('NOTION_NOTES_DB_ID')

    if not api_key or not db_id : 
        return("Error : Notion api key or db id not available")

    headers = {
        "Authorization": f"Bearer {api_key}",      # space added
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28",            # changed
    }

    url = f"https://api.notion.com/v1/databases/{db_id}/query"
    print(url)

    payload={
        "filter":{
            "property":"Status",
            "select":
            {
                "equals":"Pending"
            }
        }
    }

    try:
        res=requests.post(url,headers=headers,json=payload)
        res.raise_for_status()
        data=res.json()

        notes=[]
        for page in data.get("results",[]):
            props=page.get("properties",{})
            title_list=props.get("Note",{}).get("title",{})
            note_contet=title_list[0].get("text",{}).get("content","") if title_list else "Untitled Note"
            notes.append(note_contet)

        return notes

    except Exception as e:
        return [f"Error in fetching notes :{str(e)}"]



@tool
def add_notes(note:str)-> list:
    """" Adding the notes to  Notion """
    api_key=os.getenv('NOTION_API_KEY')
    db_id=os.getenv('NOTION_NOTES_DB_ID')
    
    if not api_key or not db_id : 
            return("Error : Notion api key or db id not available")
    
    headers = {
            "Authorization": f"Bearer {api_key}",      # space added
            "Content-Type": "application/json",
            "Notion-Version": "2022-06-28",            # changed
        }
    
    url = "https://api.notion.com/v1/pages"
    
    payload={
            "parent":{"database_id":db_id},
            "properties":{
                  "Note":{
                        "title":[{"text":{"content":note}}]
                  },
                  "Status":{
                        "select":{"name":"Pending"}
                  }
            }
        }
    try:
             res=requests.post(url,headers=headers,json=payload)
             res.raise_for_status()
             return f"Note added successfully:{note}"
    
    except Exception as e:
            return f"Error adding notes : {str(e)}"
              
