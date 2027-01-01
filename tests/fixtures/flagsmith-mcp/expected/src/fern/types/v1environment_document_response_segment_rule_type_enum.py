

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V1EnvironmentDocumentResponseSegmentRuleTypeEnum(enum.StrEnum):
    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V1EnvironmentDocumentResponseSegmentRuleTypeEnum.ALL:
            return all_()
        if self is V1EnvironmentDocumentResponseSegmentRuleTypeEnum.ANY:
            return any()
        if self is V1EnvironmentDocumentResponseSegmentRuleTypeEnum.NONE:
            return none()
