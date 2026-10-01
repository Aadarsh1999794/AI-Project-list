from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
load_dotenv()
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly tutor."),
    MessagesPlaceholder("history"),              
    ("human", "{question}"),                     
])
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3
)
chain = prompt | model

history = [HumanMessage("My name is Aadarsh."), AIMessage("Hi Aadarsh!")]
print(chain.invoke({"history": history, "question": "What's my name?"}).content)