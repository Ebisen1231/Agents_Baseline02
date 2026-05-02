from agents.langchain_single import agent, run_once


if __name__ == "__main__":
    while True:
        user_input = input("入力してください（終了: exit）: ").strip()
        if user_input.lower() == "exit":
            break
        run_once(user_input)
