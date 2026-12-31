

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SegmentRuleTypeEnum(enum.StrEnum):
    """
    * `ALL` - all
    * `ANY` - any
    * `NONE` - none
    """

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SegmentRuleTypeEnum.ALL:
            return all_()
        if self is SegmentRuleTypeEnum.ANY:
            return any()
        if self is SegmentRuleTypeEnum.NONE:
            return none()
