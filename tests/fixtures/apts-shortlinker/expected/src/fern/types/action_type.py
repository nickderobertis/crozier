

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionType(enum.StrEnum):
    """
    配置 Action 类型枚举

    用于标识配置项可执行的操作（如生成 token）。
    这是一个与 ValueType 正交的概念 - 任何类型的配置都可以有可选的 action。
    """

    GENERATE_TOKEN = "generate_token"

    def visit(self, generate_token: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActionType.GENERATE_TOKEN:
            return generate_token()
