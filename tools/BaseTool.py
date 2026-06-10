from abc import ABC, abstractmethod


class BaseTool(ABC):
    """
    所有工具的父类。
    每个工具都必须有 name、description 和 run 方法。
    """

    name: str
    description: str

    @abstractmethod
    def run(self, input_text: str) -> str:
        """
        执行工具逻辑。
        子类必须实现这个方法。
        """
        pass