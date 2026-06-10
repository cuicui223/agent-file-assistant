from pathlib import Path

import pandas as pd

from tools.BaseTool import BaseTool


class ExcelTool(BaseTool):
    """
    表格工具：分析 CSV 文件
    """

    name = "excel_tool"
    description = "用于分析 csv 表格文件，返回行数、列名和数值列均值"

    def analyze_csv(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        df = pd.read_csv(path)

        rows = len(df)
        columns = list(df.columns)

        report = []
        report.append(f"行数: {rows}")
        report.append(f"列名: {columns}")

        numeric_df = df.select_dtypes(include="number")

        if not numeric_df.empty:
            report.append("数值列均值:")
            report.append(str(numeric_df.mean()))

        return "\n".join(report)

    def run(self, input_text: str) -> str:
        return self.analyze_csv(input_text)