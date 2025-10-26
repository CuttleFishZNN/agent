from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

chat_model = ChatOpenAI(
    model="qwen-plus",
    # api_key="sk-09be8faf21be4a5296ee3bad13aeec17",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.7
)

messages = [
    SystemMessage(content="你是一个有用的助手。"),
    HumanMessage(content="请介绍一下你自己。")
]

response = chat_model.invoke(messages)
print(response.content)
