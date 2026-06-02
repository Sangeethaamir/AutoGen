#Sangeetha

import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import SelectorGroupChat
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
open_router_api_key = os.getenv("OPEN_ROUTER_API_KEY")
open_router_model_client =  OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model="deepseek/deepseek-v4-flash",
    api_key = open_router_api_key,
    model_info={
        "family":'deepseek',
        "vision" :True,
        "function_calling":True,
        "json_output": False
    }
)
async def main():
    English_Professor_agent = AssistantAgent(
    name = 'helpful_agent',
    model_client = open_router_model_client,
    system_message='You are a helpful English Professor Agent'
)
    result = await English_Professor_agent.run(task = 'Teach me one vocabulary with simple meanings for it?')
    #print(result.messages)
    print(result.messages[-1].content)
    result1 = await English_Professor_agent.run(task = 'Who is the English author of Romeo and Juliet?')
    #print(result1.messages)
    print(result1.messages[-1].content)

asyncio.run(main())

#output:
# Absolutely! Let’s learn a new word together.

# **Word:** **Benevolent**  
# **Simple meaning:** Kind and generous; wanting to help others.  
# **Easy explanation:** A benevolent person is someone who does good things for other people without expecting anything in return.  
# **Example sentence:** The benevolent old man donated his savings to build a school for poor children.
# Great question! The English author of **Romeo and Juliet** is **William Shakespeare**.

# - **Simple meaning:** He was a famous playwright and poet from England, often called the greatest writer in the English language.
# - **Easy explanation:** Shakespeare wrote many plays and poems about love, tragedy, comedy, and history. *Romeo and Juliet* is one of his most famous love stories.
# - **Fun fact:** He wrote it around 1597, and it's still performed and studied all over the world today.