

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValueSourceType(enum.StrEnum):
    NONE = "none"
    CONNECTOR_CALLBACK = "connectorCallback"
    STATIC_LIST = "staticList"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        connector_callback: typing.Callable[[], T_Result],
        static_list: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValueSourceType.NONE:
            return none()
        if self is ValueSourceType.CONNECTOR_CALLBACK:
            return connector_callback()
        if self is ValueSourceType.STATIC_LIST:
            return static_list()
