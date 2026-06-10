from tools import BaseTool


class ToolManager:
    """
    工具管理器：负责注册工具、查找工具、执行工具
    """

    def __init__(self):
        self.tools: dict[str, BaseTool] = {}

    def register_tool(self, tool: BaseTool) -> None:
        self.tools[tool.name] = tool

    def get_tool(self, tool_name: str) -> BaseTool | None:
        return self.tools.get(tool_name)

    def list_tools(self) -> str:
        tool_infos = []

        for tool in self.tools.values():
            tool_infos.append(
                f"- {tool.name}: {tool.description}"
            )

        return "\n".join(tool_infos)

    def run_tool(self, tool_name: str, input_text: str) -> str:
        tool = self.get_tool(tool_name)

        if tool is None:
            return f"工具不存在: {tool_name}"

        return tool.run(input_text)