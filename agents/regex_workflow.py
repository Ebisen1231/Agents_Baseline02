from dotenv import load_dotenv
from langchain.agents import create_agent
from tools.basic_tools import add, lookup_lab_info
import re

load_dotenv()

agent = create_agent(
    model="openai:gpt-5.4-nano",
    tools=[add, lookup_lab_info],
    system_prompt=(
        "あなたは役に立つアシスタントです。"
        "各依頼を順番に処理してください。"
        "計算が必要なら add を使ってください。"
        "研究室や研究テーマに関する情報が必要なら lookup_lab_info を使ってください。"
        "質問が複数段階に分かれている場合は、前の結果を踏まえて次を考えてください。"
    ),
)


def split_into_subtasks(text: str) -> list[str]:
    """
    日本語の複合依頼をざっくり分解する。
    完璧でなくてよい。まずは 'あと', 'その後', 'そして', '次に' を目印に分ける。
    """
    parts = re.split(r"(?:そのあと|その後|あと|そして|次に)", text)
    parts = [p.strip(" 。、\n\t") for p in parts if p.strip(" 。、\n\t")]
    return parts if parts else [text]


def run_single_task(user_input: str):
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        }
    )
    return result


def extract_final_text(result) -> str:
    last = result["messages"][-1]
    return getattr(last, "content", str(last))


def run_pipeline(user_input: str):
    subtasks = split_into_subtasks(user_input)

    print("\n" + "=" * 80)
    print(f"ORIGINAL USER INPUT: {user_input}")
    print("=" * 80)
    print(f"SUBTASKS: {subtasks}")
    print("=" * 80)

    step_results = []

    for i, task in enumerate(subtasks, start=1):
        if i == 1:
            current_input = task
        else:
            prev = "\n".join(
                [f"- Step {j}: {text}" for j, text in enumerate(step_results, start=1)]
            )
            current_input = (
                f"これまでの結果:\n{prev}\n\n"
                f"次の依頼:\n{task}\n\n"
                "必要なら利用可能なツールを使って答えてください。"
            )

        result = run_single_task(current_input)
        final_text = extract_final_text(result)
        step_results.append(final_text)

        print(f"\n[STEP {i}]")
        print("-" * 80)
        print(f"INPUT TO AGENT: {current_input}")
        print("-" * 80)
        for msg in result["messages"]:
            msg.pretty_print()
        print("-" * 80)
        print(f"FINAL TEXT: {final_text}")
        print("-" * 80)

    if len(step_results) == 1:
        final_answer = step_results[0]
    else:
        summary_prompt = (
            "以下の各ステップ結果を踏まえて、全体として自然な日本語で最終回答をまとめてください。\n\n"
            + "\n".join([f"Step {i}: {text}" for i, text in enumerate(step_results, start=1)])
        )
        summary_result = run_single_task(summary_prompt)
        final_answer = extract_final_text(summary_result)

        print(f"\n[FINAL MERGE]")
        print("-" * 80)
        for msg in summary_result["messages"]:
            msg.pretty_print()
        print("-" * 80)

    print("\n" + "=" * 80)
    print("FINAL ANSWER")
    print("=" * 80)
    print(final_answer)
    print("=" * 80 + "\n")


if __name__ == "__main__":
    while True:
        user_input = input("入力してください（終了は exit）> ").strip()
        if user_input.lower() == "exit":
            break
        run_pipeline(user_input)