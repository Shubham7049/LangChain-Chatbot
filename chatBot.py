#prompt
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(
     repo_id="Qwen/Qwen3.6-35B-A3B",
     task="text-generation",
)

model=ChatHuggingFace(llm=llm)

# model=ChatOpenAI()

#problem chat history is not there
# while True:
#   user_input=input('You:')
#   if user_input=='exit':
#     break
#   result=model.invoke(user_input)
#   print('AI: ',result.content)




# chat_history=[]

# while True:
#   user_input=input('You:')
#   chat_history.append(user_input)
#   if user_input=='exit':
#     break
#   result=model.invoke(chat_history)
#   chat_history.append(result.content)
#   print('AI: ',result.content)



#integreting messages

chat_history=[
  SystemMessage(content='You are a Good Assistant')
]

while True:
  user_input=input('You:')
  chat_history.append(HumanMessage(content=user_input))
  if user_input=='exit':
    break
  result=model.invoke(chat_history)
  chat_history.append(AIMessage(content=result.content))
  print('AI: ',result.content)

    