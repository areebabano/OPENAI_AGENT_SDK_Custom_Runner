# ----------------------------- CUSTOM RUNNER --------------------------------------

import os

import asyncio

from dotenv import load_dotenv

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    Runner
)

from agents.run import AgentRunner, set_default_agent_runner

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

# ======================== Custom Runner ======================

class CustomAgentRunner(AgentRunner):
    async def run(self, starting_agent, input, **kwargs):
        print("--------------------- CustomAgentRunner.run() --------------------------")

        result = await super().run(
            starting_agent,
            input,
            **kwargs
        )

        return result
    
set_default_agent_runner(CustomAgentRunner())

agent: Agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant",
    model=model
)
    
async def main():
    result: Runner = await Runner.run(
    agent,
    "Hy! How are you?",
    )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

