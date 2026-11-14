import os
from dotenv import load_dotenv

# environ bits
load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError("Gimme an API key, ya git!")

from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

import argparse

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Type here")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    response = client.chat.completions.create(
    model="openrouter/free",
    messages = [
    {"role": "user", "content": args.user_prompt},
]
)
    if response.usage == None:
        raise RuntimeError("I didn't get a response usage object. So no response for you!!!")
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print(f"Response")
    print(f"{response.choices[0].message.content}")



main()
