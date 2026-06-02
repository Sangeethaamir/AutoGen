#Sangeetha
#RoundRobin--Fixed order always--->Planner → Coder → Reviewer → Planner → Coder → Reviewer ...contines till TERMINATE is mentioned.
#Shared conversation history — every agent sees all the messages from all previous turns.

# Planner  → breaks task into steps
# Coder    → writes the Python function
# Reviewer → checks code, says TERMINATE when happy
import asyncio
import os

from dotenv import load_dotenv
from autogen_core.models import ModelInfo
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv('.env',override=True) 

model_client = OpenAIChatCompletionClient(
    model="llama-3.3-70b-versatile",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY"),
    model_info=ModelInfo(
        vision=False,
        function_calling=True,
        json_output=True,
        family="unknown",
        structured_output=False
    )
)
from autogen_agentchat.agents import (AssistantAgent)

story_agent = AssistantAgent(
    name = 'story_agent',
    model_client=model_client,
    system_message='You are a creating writer. Generate a short story about a brave knight and a dragon.'
)



    # Define all the agents
planner = AssistantAgent(
        name="Planner",
        model_client=model_client,
        system_message="""You are a planning expert.
        When given a task, break it into clear steps.
        Hand off to the Coder once the plan is ready."""
    )

coder = AssistantAgent(
        name="Coder",
        model_client=model_client,
        system_message="""You are a Python expert.
        Take the plan from the Planner and write clean Python code.
        Hand off to the Reviewer when done."""
    )

reviewer = AssistantAgent(
        name="Reviewer",
        model_client=model_client,
        system_message="""You are a code reviewer.
        Review the code for bugs, edge cases, and improvements.
        When satisfied, end your message with TERMINATE."""
    )

    # Termination: stop when "TERMINATE" is mentioned 
termination = TextMentionTermination("TERMINATE")

    # Team: agents take turns in order (round-robin) 
team = RoundRobinGroupChat(
        participants=[planner, coder, reviewer],
        max_turns=6,  # safety to prevent infinite loops
        termination_condition=termination
    )
    

async def test_team():
    task = TextMessage(
        content='Write a short story a brave boy and his Pokemon. Keep it up to 50 words',
        source='user'
    )

    result = await team.run(task=task)
    for each_agent_message in result.messages:
        print(f'{each_agent_message.source} : {each_agent_message.content}')

asyncio.run(test_team())
        

# Output:
# user : Write a short story a brave boy and his Pokemon. Keep it up to 50 words
# Planner : A brave boy and his Pikachu battled fierce foes, their bond unbreakable. With a cry of "Pika, go!", they charged forward, conquering challenges together.
# Coder : ```python
# # No code needed, user asked for a short story instead of a plan to code
# # Short story has been provided: 
# # A brave boy and his Pikachu battled fierce foes, their bond unbreakable. With a cry of "Pika, go!", they charged forward, conquering challenges together.
# ```
# Reviewer : No code was provided to review. The request was for a short story, which was successfully delivered. Since there is no code to examine for bugs, edge cases, or improvements, this review is complete. TERMINATE