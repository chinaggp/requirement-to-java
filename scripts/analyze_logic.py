import sys
import re

def analyze_logic(content):
    """
    分析 Markdown 或 文本内容中的业务逻辑、公式或状态转换。
    """
    logic_points = []
    
    # 查找带有“如果...则...”逻辑的行
    if_then_pattern = r"(如果.*?[,，则].*?)"
    matches = re.findall(if_then_pattern, content)
    for m in matches:
        logic_points.append(f"发现逻辑点: {m.strip()}")
        
    # 查找可能的公式
    formula_pattern = r"(.*?[=<>].*?)"
    matches = re.findall(formula_pattern, content)
    for m in matches:
        if any(c in m for c in "+-*/"):
            logic_points.append(f"发现可能公式: {m.strip()}")

    return logic_points

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python analyze_logic.py <input_file>")
        sys.exit(1)
        
    file_path = sys.argv[1]
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    results = analyze_logic(content)
    for res in results:
        print(res)
