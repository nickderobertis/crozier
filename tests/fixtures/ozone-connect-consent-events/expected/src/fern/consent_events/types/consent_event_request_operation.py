

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ConsentEventRequestOperation(enum.StrEnum):
    POST = "post"
    PATCH = "patch"

    def visit(self, post: typing.Callable[[], T_Result], patch: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConsentEventRequestOperation.POST:
            return post()
        if self is ConsentEventRequestOperation.PATCH:
            return patch()
