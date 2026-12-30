

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListNativeAudioDevicesRequestRefresh(enum.StrEnum):
    ONE = "1"

    def visit(self, one: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListNativeAudioDevicesRequestRefresh.ONE:
            return one()
