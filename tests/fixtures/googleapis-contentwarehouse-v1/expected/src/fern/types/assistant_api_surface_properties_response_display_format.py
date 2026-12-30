

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSurfacePropertiesResponseDisplayFormat(enum.StrEnum):
    """
    If this field is unset, the response format is unknown
    """

    SINGLE_ITEM = "SINGLE_ITEM"
    MULTIPLE_ITEMS = "MULTIPLE_ITEMS"
    FULL_HISTORY = "FULL_HISTORY"

    def visit(
        self,
        single_item: typing.Callable[[], T_Result],
        multiple_items: typing.Callable[[], T_Result],
        full_history: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSurfacePropertiesResponseDisplayFormat.SINGLE_ITEM:
            return single_item()
        if self is AssistantApiSurfacePropertiesResponseDisplayFormat.MULTIPLE_ITEMS:
            return multiple_items()
        if self is AssistantApiSurfacePropertiesResponseDisplayFormat.FULL_HISTORY:
            return full_history()
