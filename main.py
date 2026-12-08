from encodings import undefined

from ollama import chat

from tools import create_file
from tools import read_file

# from source_data.main import scrapper
# from  source_data.xpaths import *






# create_file()
tools={"create_file":create_file,
       "read_file":read_file
       # "scrapper":scrapper
       }
tools_schema=[
    {
    "type":"function",
    "function":{
        "name":"create_file",
        "description":"A function to create file",
        "parameters":{
            "type":"object",
            "properties":{"path":{"type":"string"},"content":{"type":"string"}},
            "required":["path"],

        },

    }
},
    {
    "type":"function",
    "function":{
        "name":"read_file",
        "description":"A function to read file",
        "parameters":{
            "type":"object",
            "properties":{"path":{"type":"string"}},
            "required":["path"],

        },

    }
},
#     {
#     "type":"function",
#     "function":{
#         "name":"scrapper",
#         "description":"A function to search on web to get a details on product",
#         "parameters":{
#             "type":"object",
#             "properties":{"keyword":{"type":"string"},"site_url":{"type":"string"}},
#             "required":["site_url"],
#
#         },
#
#     }
# },
]


message=[{"role":"system","content":"you ara a sales admin and Expert Marketer"}]


def agentic():

    while True:
        prompt=input("enter your message : ")
        if prompt.strip().lower() in("exit","quit") :
            break
        message.append({"role":"user","content":prompt})
        agent=chat(
            model="qwen3.5:9b",
            messages=message,
            tools=tools_schema,
        )

        msg=agent.message
        message.append(msg)
        print(msg)
        if msg.tool_calls ==None or msg.tool_calls == undefined :
            print("BOT: ")
            print(agent.message.content)
        if msg.get("tool_calls"):
            for call in msg["tool_calls"]:
                try:

                    fn_name = call["function"]["name"]
                    print(fn_name)
                    args = call["function"]["arguments"]
                    print(args)
                    result=tools[fn_name](**args)
                    message.append({"role":"tool",
                                    "tool_call_id":call.get("id"),
                                    "name":fn_name,
                                    "content":str(result)
                                    })
                except Exception as e:
                    print("Error")
                    print(e)
            agent=chat(
                model="qwen3.5:9b",
                messages=message,
                tools=tools_schema,
            )
            print("BOT : " ,agent.message.content)
agentic()