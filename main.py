from agent.simple_agent import SimpleAgent
from agent.tool_manager import ToolManager
from logger import setup_logger
from tools import ExcelTool, FileTool, LLMTool


def main():
    logger = setup_logger()

    logger.info("Agent 文件助手 v2 启动")

    tool_manager = ToolManager()

    tool_manager.register_tool(FileTool())
    tool_manager.register_tool(ExcelTool())
    tool_manager.register_tool(LLMTool())

    agent = SimpleAgent(tool_manager)

    print("=" * 50)
    print("Agent 文件助手 v2")
    print("输入示例：")
    print("读取 data/demo.txt")
    print("分析 data/students.csv")
    print("输入 exit 退出")
    print("=" * 50)

    while True:
        user_input = input("请输入任务：")

        if user_input.lower() in ["exit", "quit", "q"]:
            print("已退出 Agent 文件助手")
            break

        try:
            logger.info(f"用户输入：{user_input}")

            result = agent.run(user_input)

            logger.info("任务执行成功")

            print()
            print(result)
            print("-" * 50)

        except Exception as e:
            logger.exception(f"任务执行失败：{e}")
            print("任务执行失败，请查看 logs/app.log")


if __name__ == "__main__":
    main()