from dotenv import load_dotenv
from langchain.agents import create_agent
from tools.basic_tools import add_for_single as add
from tools.basic_tools import lookup_lab_info_for_single as lookup_lab_info

load_dotenv()

agent = create_agent(
    model="openai:gpt-5.4-mini",
    tools=[add, lookup_lab_info],
    system_prompt=(
        "あなたは役に立つアシスタントです。"
        "各依頼を順番に処理してください。"
        "計算が必要なら add を使ってください。"
        "研究室や研究テーマに関する情報が必要なら lookup_lab_info を使ってください。"
        "質問が複数段階に分かれている場合は、前の結果を踏まえて次を考えてください。"
    ),
)


def run_once(user_input: str):
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        }
    )

    print("\n" + "=" * 80)
    print(f"USER: {user_input}")
    print("=" * 80)

    for msg in result["messages"]:
        msg.pretty_print()

    print("\n")


if __name__ == "__main__":
    while True:
        user_input = input("入力してください（終了は exit）> ").strip()
        if user_input.lower() == "exit":
            break
        run_once(user_input)