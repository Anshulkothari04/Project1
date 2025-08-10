from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq  
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmetic calculations with numbers."""
    return f"The sum of {a} and {b} is {a + b}"

@tool
def say_hello(name: str) -> str:
    """Useful for greeting the user."""
    return f"Hello {name}, I hope you are well today."

def main():
    model = ChatGroq(
    model_name="llama3-70b-8192",  # ✅ Supported and high-quality model
    temperature=0,
)

    tools = [calculator, say_hello]

    # Create the agent with tools
    agent_executor = create_react_agent(model, tools)

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == "quit":
            break
        
        print("\nAssistant: ", end="")
        try:
            for chunk in agent_executor.stream({"messages": [HumanMessage(content=user_input)]}):
                if "agent" in chunk and "messages" in chunk["agent"]:
                    for message in chunk["agent"]["messages"]:
                        print(message.content, end="")
        except Exception as e:
            print(f"\nError: {e}")
        print()

if __name__ == "__main__":
    main()


            
            


    
    
          



