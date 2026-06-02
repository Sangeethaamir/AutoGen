# Author: Sangeetha
#implementing a dummy tool to see the interaction.

import os
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
import asyncio

load_dotenv('.env',override=True)
# Tool
async def get_weather(city: str) -> str:
    return f"The weather in {city} is 32°C and sunny."


async def main():
    model_client = OpenAIChatCompletionClient( model="llama-3.3-70b-versatile",base_url="https://api.groq.com/openai/v1",api_key=os.environ.get("GROQ_API_KEY"),
    model_info={"vision": False,"function_calling": True,"json_output": True,"family": "unknown",})
   

    Weather_assistant = AssistantAgent(
        name="weather_agent",
        model_client=model_client,
        tools=[get_weather],
        system_message="""
        You are a helpful assistant.
        Use the weather tool whenever weather information is requested.
        """
    )

    result = await Weather_assistant.run(task="What is the weather in Chennai?")

    print(result.messages[-1].content)

    await model_client.close()

asyncio.run(main()) #asyncio.run(main()) is used to start and run an asynchronous function.

#output:The weather in Chennai is 32°C and sunny.