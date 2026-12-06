

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReasoningEffort(enum.StrEnum):
    """
    **o1 and o3-mini models only**

    Constrains effort on reasoning for
    [reasoning models](https://platform.openai.com/docs/guides/reasoning).
    Currently supported values are `low`, `medium`, and `high`. Reducing
    reasoning effort can result in faster responses and fewer tokens used
    on reasoning in a response.
    """

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReasoningEffort.LOW:
            return low()
        if self is ReasoningEffort.MEDIUM:
            return medium()
        if self is ReasoningEffort.HIGH:
            return high()
