

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreationPolicy(enum.StrEnum):
    """
    An enumeration.
    """

    REUSE = "reuse"
    REUSE_OR_CREATE = "reuse-or-create"

    def visit(self, reuse: typing.Callable[[], T_Result], reuse_or_create: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreationPolicy.REUSE:
            return reuse()
        if self is CreationPolicy.REUSE_OR_CREATE:
            return reuse_or_create()
