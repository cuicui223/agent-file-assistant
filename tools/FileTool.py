from pathlib import Path

from tools.BaseTool import BaseTool


class FileTool(BaseTool):
    """
    文件工具：读取 txt / md 文件
    """

    name = "file_tool"
    description = "用于读取 txt 或 md 文本文件内容"

    def read_text(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        if path.suffix not in [".txt", ".md"]:
            raise ValueError("当前只支持 .txt 和 .md 文件")

        return path.read_text(encoding="utf-8")

    def count_chars(self, text: str) -> int:
        return len(text)

    def count_lines(self, text: str) -> int:
        return len(text.splitlines())

    def save_markdown(self, content: str, output_path: str) -> None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def run(self, input_text: str) -> str:
        content = self.read_text(input_text)

        char_count = self.count_chars(content)
        line_count = self.count_lines(content)

        return f"""文件读取成功。

文件路径：{input_text}

字符数：{char_count}

行数：{line_count}

文件内容：

{content}
"""