

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchRequestInputMethod(enum.StrEnum):
    """
    The HTTP method to be used for the request. Currently only `POST` is supported.
    """

    POST = "POST"

    def visit(self, post: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchRequestInputMethod.POST:
            return post()
