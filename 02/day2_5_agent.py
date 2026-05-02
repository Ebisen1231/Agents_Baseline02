from agents.regex_workflow import (
    agent,
    extract_final_text,
    run_pipeline,
    run_single_task,
    split_into_subtasks,
)


if __name__ == "__main__":
    while True:
        user_input = input("入力してください（終了: exit）: ").strip()
        if user_input.lower() == "exit":
            break
        run_pipeline(user_input)
