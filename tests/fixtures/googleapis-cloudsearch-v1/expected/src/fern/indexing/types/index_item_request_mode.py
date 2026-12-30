

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class IndexItemRequestMode(enum.StrEnum):
    """
    Required. The RequestMode for this request.
    """

    UNSPECIFIED = "UNSPECIFIED"
    SYNCHRONOUS = "SYNCHRONOUS"
    ASYNCHRONOUS = "ASYNCHRONOUS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        synchronous: typing.Callable[[], T_Result],
        asynchronous: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexItemRequestMode.UNSPECIFIED:
            return unspecified()
        if self is IndexItemRequestMode.SYNCHRONOUS:
            return synchronous()
        if self is IndexItemRequestMode.ASYNCHRONOUS:
            return asynchronous()
