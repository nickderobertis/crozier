

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCommonDocumentAccessType(enum.StrEnum):
    """
    Access type, i.e., whether the user has access to the document or not.
    """

    UNKNOWN_ACCESS = "UNKNOWN_ACCESS"
    ALLOWED = "ALLOWED"
    NOT_ALLOWED = "NOT_ALLOWED"

    def visit(
        self,
        unknown_access: typing.Callable[[], T_Result],
        allowed: typing.Callable[[], T_Result],
        not_allowed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCommonDocumentAccessType.UNKNOWN_ACCESS:
            return unknown_access()
        if self is EnterpriseTopazSidekickCommonDocumentAccessType.ALLOWED:
            return allowed()
        if self is EnterpriseTopazSidekickCommonDocumentAccessType.NOT_ALLOWED:
            return not_allowed()
