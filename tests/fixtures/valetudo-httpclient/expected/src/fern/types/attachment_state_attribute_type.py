

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttachmentStateAttributeType(enum.StrEnum):
    DUSTBIN = "dustbin"
    WATERTANK = "watertank"
    MOP = "mop"

    def visit(
        self,
        dustbin: typing.Callable[[], T_Result],
        watertank: typing.Callable[[], T_Result],
        mop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttachmentStateAttributeType.DUSTBIN:
            return dustbin()
        if self is AttachmentStateAttributeType.WATERTANK:
            return watertank()
        if self is AttachmentStateAttributeType.MOP:
            return mop()
