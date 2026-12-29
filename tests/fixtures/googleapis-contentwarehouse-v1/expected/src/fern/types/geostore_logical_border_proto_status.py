

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLogicalBorderProtoStatus(enum.StrEnum):
    """
    The logical border status identifies its legal status. This is similar to the BorderStatus present within border segments, but applies to the group as a whole.
    """

    STATUS_UNSPECIFIED = "STATUS_UNSPECIFIED"
    STATUS_NORMAL = "STATUS_NORMAL"
    STATUS_DISPUTED = "STATUS_DISPUTED"

    def visit(
        self,
        status_unspecified: typing.Callable[[], T_Result],
        status_normal: typing.Callable[[], T_Result],
        status_disputed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreLogicalBorderProtoStatus.STATUS_UNSPECIFIED:
            return status_unspecified()
        if self is GeostoreLogicalBorderProtoStatus.STATUS_NORMAL:
            return status_normal()
        if self is GeostoreLogicalBorderProtoStatus.STATUS_DISPUTED:
            return status_disputed()
