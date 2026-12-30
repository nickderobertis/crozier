

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickDocumentGroupGroupType(enum.StrEnum):
    """
    Document group type
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    ALL = "ALL"

    def visit(self, unknown_type: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is EnterpriseTopazSidekickDocumentGroupGroupType.UNKNOWN_TYPE:
            return unknown_type()
        if self is EnterpriseTopazSidekickDocumentGroupGroupType.ALL:
            return all_()
