

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCommonDocumentProvenance(enum.StrEnum):
    """
    Document provenance.
    """

    UNKNOWN_PROVENANCE = "UNKNOWN_PROVENANCE"
    CALENDAR_DESCRIPTION = "CALENDAR_DESCRIPTION"
    CALENDAR_ATTACHMENT = "CALENDAR_ATTACHMENT"
    MINED = "MINED"
    CALENDAR_ASSIST_ATTACHMENT = "CALENDAR_ASSIST_ATTACHMENT"

    def visit(
        self,
        unknown_provenance: typing.Callable[[], T_Result],
        calendar_description: typing.Callable[[], T_Result],
        calendar_attachment: typing.Callable[[], T_Result],
        mined: typing.Callable[[], T_Result],
        calendar_assist_attachment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCommonDocumentProvenance.UNKNOWN_PROVENANCE:
            return unknown_provenance()
        if self is EnterpriseTopazSidekickCommonDocumentProvenance.CALENDAR_DESCRIPTION:
            return calendar_description()
        if self is EnterpriseTopazSidekickCommonDocumentProvenance.CALENDAR_ATTACHMENT:
            return calendar_attachment()
        if self is EnterpriseTopazSidekickCommonDocumentProvenance.MINED:
            return mined()
        if self is EnterpriseTopazSidekickCommonDocumentProvenance.CALENDAR_ASSIST_ATTACHMENT:
            return calendar_assist_attachment()
