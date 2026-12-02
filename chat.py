
from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
from langchain_groq import ChatGroq

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.9
)

messages = [SystemMessage(content="You are a intelligent Ai assistant.")]

print("---------------- Welcome to the Boat Chat! ----------------\n")
print("Type 0 to exit the chat.\n")

while True:
    prompt = input("\nYou: ")

    if prompt == "0":
        print("Boat: Goodbye!")
        break

    messages.append(HumanMessage(content=prompt))

    response = model.invoke(messages)

    messages.append(AIMessage(content=response.content))

    print("\nBoat:", response.content)

print(messages)
