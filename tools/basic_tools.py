from langchain.tools import tool


@tool
def add(a: int, b: int) -> str:
    """
    2つの整数の和を返す。
    加算や足し算の和を求める依頼があるときに使う。
    1回の呼び出しでは1つの加算だけを行う。
    """
    return str(a + b)


@tool
def lookup_lab_info(query: str) -> str:
    """
    研究室、研究テーマ、現在の学習内容に関する情報を返す。
    """
    q = query.strip()

    if "研究室名" in q or "研究室の名前" in q or "所属研究室" in q:
        return "現在の所属先は井上研究室です。"

    if "研究テーマ" in q or "何を学ぶ" in q or "テーマ" in q:
        return "現在は LLM・エージェント系システムの設計と評価を学習・検討中です。"

    if "今日" in q or "Day2" in q or "学習内容" in q:
        return "Day2では複数ツールの選択と使用の観察を行っています。"

    return "該当情報が見つかりませんでした。"


@tool("add")
def add_for_single(a: int, b: int) -> int:
    """2つの整数を足す。整数同士の加算が必要なときに使う。"""
    return a + b


@tool("lookup_lab_info")
def lookup_lab_info_for_single(query: str) -> str:
    """研究室や現在の学習状況に関する簡単な情報を返す。"""
    q = query.strip()

    if "研究室名" in q or "研究室の名前" in q:
        return "現在の所属先は井上研究室です。"

    if "研究テーマ" in q or "何を学ぶ" in q:
        return "LLM・エージェント系システムの設計と評価を学習・検討中です。"

    if "今日" in q or "Day2" in q:
        return "Day2では複数ツールの選択と使用の観察を行っています。"

    return "該当情報が見つかりませんでした。"
