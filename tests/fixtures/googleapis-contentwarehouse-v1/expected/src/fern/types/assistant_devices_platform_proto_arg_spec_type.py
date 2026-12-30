

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoArgSpecType(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    BOOL = "BOOL"
    INTEGER = "INTEGER"
    OPTION = "OPTION"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        option: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantDevicesPlatformProtoArgSpecType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is AssistantDevicesPlatformProtoArgSpecType.BOOL:
            return bool_()
        if self is AssistantDevicesPlatformProtoArgSpecType.INTEGER:
            return integer()
        if self is AssistantDevicesPlatformProtoArgSpecType.OPTION:
            return option()
