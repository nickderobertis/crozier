

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDeviceRequestFields(enum.StrEnum):
    ALL = "all"
    DEFAULT = "default"

    def visit(self, all_: typing.Callable[[], T_Result], default: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetDeviceRequestFields.ALL:
            return all_()
        if self is GetDeviceRequestFields.DEFAULT:
            return default()
