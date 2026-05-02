from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("openai:gpt-5.4-nano", temperature=0)
response = model.invoke("2+2を計算して、数字だけを答えてください。")
print(response.content)