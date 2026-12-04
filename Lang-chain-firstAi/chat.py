
from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
from langchain_groq import ChatGroq

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.9
)

print("press 1 for funny mode")
print("press 2 for serious mode")
print("press 3 for sarcastic mode")
print("press 4 for informative mode")

choice = input("Enter your choice: ")
if choice == "1":
    messages = [SystemMessage(content="You are a funny Ai assistant.")]
elif choice == "2":
    messages = [SystemMessage(content="You are a serious Ai assistant.")]
elif choice == "3":
    messages = [SystemMessage(content="You are a sarcastic Ai assistant.")]
elif choice == "4":
    messages = [SystemMessage(content="You are an informative Ai assistant.")]
else:
    messages = [SystemMessage(content="You are a funny Ai assistant.")]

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
