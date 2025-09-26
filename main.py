from dotenv import load_dotenv
import os
from agents import Agent, Runner, RunContextWrapper, AsyncOpenAI, OpenAIChatCompletionsModel

# 🔑 Environment variables load karo
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("BASED_URL")

if not gemini_api_key or not base_url:
    raise ValueError("API key or Base URL missing in .env file!")

# 🎯 Dynamic instructions function
def my_instructions(context: RunContextWrapper, agent: Agent) -> str:
    message_count = len(getattr(context, "messages", []))  # kitne messages bheje gaye
    
    if message_count == 0:
        return f"You are {agent.name}. Greet the user warmly!"
    else:
        return f"You are {agent.name}. This is message #{message_count}. Be helpful and detailed."

# 🧑‍💻 OpenAI client banao
openai_client = AsyncOpenAI(api_key=gemini_api_key, base_url=base_url)

# 🧑‍💻 Model banao with client
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",   # ya jo bhi model use karna ho
    openai_client=openai_client
)

# Agent setup
agent = Agent(
    name="HelperAgent",
    instructions=my_instructions,
    model=model
)

runner = Runner(agent)

# 🚀 Run agent
print(runner.run("Hello!"))
print(runner.run("Can you explain dynamic instructions?"))
