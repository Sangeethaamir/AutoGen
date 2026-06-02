import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPEN_ROUTER_API_KEY')

class PlanetInfo(BaseModel):
    name: str
    color: str
    distance_miles: int

model_client = OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model="deepseek/deepseek-v4-flash",
    api_key = api_key,
    model_info={
        "family":'deepseek',
        "vision" :True,
        "function_calling":True,
        "json_output": True,
        "structured_output": True
    },
    response_format=PlanetInfo
)

agent = AssistantAgent(
    name='planet_agent',
    model_client=model_client,
    system_message="You are a helpful assistant that provides information about planets. in the structure JSON"
)

async def test_structured_output():
    task = TextMessage(content = "Please provide information about Mars.",source='User')
    result = await agent.run(task=task)
    structured_response = result.messages[-1].content
    print(structured_response)
asyncio.run(test_structured_output())
    
    #Structured output:
#     {
#   "name": "Mars",
#   "color": "red",
#   "distance_miles": 141600000
# }