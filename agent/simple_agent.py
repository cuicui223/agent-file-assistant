from agent.tool_manager import ToolManager


class SimpleAgent:
    """
    简单 Agent：根据用户输入选择工具
    """

    def __init__(self, tool_manager: ToolManager):
        self.tool_manager = tool_manager

    def choose_tool(self, user_input: str) -> str:
        """
        根据用户输入选择工具。
        这是规则版 Agent，后面可以升级成大模型选择工具。
        """

        lower_input = user_input.lower()

        if ".csv" in lower_input or "表格" in user_input or "excel" in lower_input:
            return "excel_tool"

        if ".txt" in lower_input or ".md" in lower_input or "读取" in user_input:
            return "file_tool"

        if "总结" in user_input or "概括" in user_input:
            return "llm_tool"

        return "file_tool"

    def extract_input(self, user_input: str) -> str:
        """
        从用户输入中提取文件路径。
        简化版：默认用户最后一个词是文件路径。
        """

        parts = user_input.strip().split()

        if len(parts) == 0:
            return ""

        return parts[-1]

    def run(self, user_input: str) -> str:
        tool_name = self.choose_tool(user_input)
        tool_input = self.extract_input(user_input)

        result = self.tool_manager.run_tool(
            tool_name,
            tool_input
        )

        return f"""Agent 执行结果

选择工具：{tool_name}

工具输入：{tool_input}

结果：

{result}
"""