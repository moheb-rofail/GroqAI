# this files is for groq api and doesn't include openai api (doesn't use helper_functions.py)
import os
from groq import Groq

# this is for displaying the response in markdown format
#from IPython.display import display, Markdown

from dotenv import load_dotenv

# Get the API key from the .env file
load_dotenv('.env', override=True)
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

client = Groq(api_key=GROQ_API_KEY)

def print_llm_response(prompt):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
    )
    print(completion.choices[0].message.content)
    
def get_llm_response(prompt):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
    )
    return completion.choices[0].message.content

#print_llm_response("What is the capital of France?")
#display(Markdown( print_llm_response("What is the uprising programming languages in the near future?")))

while True:
    prompt = input("Enter your prompt (or 'exit' to quit): ")
    if prompt.lower() == 'exit':
        break
    print_llm_response(prompt)
    #response = print_llm_response(prompt)
    #display(Markdown(response))