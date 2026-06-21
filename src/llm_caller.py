# doc to call llm with my prompt
import os
import anthropic
from dotenv import load_dotenv
import sentence_transformer 
import json



# Libraries will now automatically detect os.environ["HF_TOKEN"]
DATA_PATH='ecomm_chatbot/data/'

# load document that stores all of the website's products' info
mustela_products_filename='mustela_products.json'

products_path=os.path.join(DATA_PATH,mustela_products_filename)
     

#load documents for retrieval

with open(products_path) as f:    
    documents=json.load(f)

#print(documents)

# Load variables from .env file
load_dotenv()


# Initialize the client (automatically reads ANTHROPIC_API_KEY from environment)
client = anthropic.Anthropic()

# State memory to hold the conversation history
conversation_history = []

print("🤖 Chatbot initialized! Type 'exit' or 'quit' to end.")


while True:

    print("\n Hello! I am here to provide you any information about our Mustela products.\n Which product would you like to hear more about?")
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
        
    if not user_input.strip():
        continue
    
    idx=sentence_transformer.retrieve_doc_idx(user_input)

    if not idx:
        print("Sorry, we have no information for your question.")
   # print(documents[idx])
    # Append user message to history
    conversation_history.append({"role": "user", "content": "You are an assistant to clients on Mustela products. Given a clients query, you will be provided with a document with the necessary information to help you answer their question"})

    conversation_history.append({"role":"user","content":user_input})
    if idx:
        conversation_history.append({"role":"user","content":documents[idx]})


    try:
        # Request a streaming response for a faster chatbot feel
        stream = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            messages=conversation_history,
            stream=True,
        )

        print("Claude: ", end="", flush=True)
        assistant_response = ""
        
        # Print tokens as they arrive from the API
        for event in stream:
            if event.type == "content_block_delta":
                print(event.delta.text, end="", flush=True)
                assistant_response += event.delta.text
        print() # New line after stream ends

        # Append assistant response to history to maintain context
        conversation_history.append({"role": "assistant", "content": assistant_response})

    except Exception as e:
        print(f"\n⚠️ Error calling Anthropic API: {e}")

