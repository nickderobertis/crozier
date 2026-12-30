

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCommonDocumentJustificationReason(enum.StrEnum):
    """
    Reason on why the document is selected. Populate for trending documents.
    """

    UNKNOWN = "UNKNOWN"
    TRENDING_IN_COLLABORATORS = "TRENDING_IN_COLLABORATORS"
    TRENDING_IN_DOMAIN = "TRENDING_IN_DOMAIN"
    FREQUENTLY_VIEWED = "FREQUENTLY_VIEWED"
    FREQUENTLY_EDITED = "FREQUENTLY_EDITED"
    NEW_UPDATES = "NEW_UPDATES"
    NEW_COMMENTS = "NEW_COMMENTS"
    EVENT_DESCRIPTION = "EVENT_DESCRIPTION"
    EVENT_ATTACHMENT = "EVENT_ATTACHMENT"
    EVENT_METADATA_ATTACHMENT = "EVENT_METADATA_ATTACHMENT"
    MINED_DOCUMENT = "MINED_DOCUMENT"
    NEW_MENTIONS = "NEW_MENTIONS"
    NEW_SHARES = "NEW_SHARES"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        trending_in_collaborators: typing.Callable[[], T_Result],
        trending_in_domain: typing.Callable[[], T_Result],
        frequently_viewed: typing.Callable[[], T_Result],
        frequently_edited: typing.Callable[[], T_Result],
        new_updates: typing.Callable[[], T_Result],
        new_comments: typing.Callable[[], T_Result],
        event_description: typing.Callable[[], T_Result],
        event_attachment: typing.Callable[[], T_Result],
        event_metadata_attachment: typing.Callable[[], T_Result],
        mined_document: typing.Callable[[], T_Result],
        new_mentions: typing.Callable[[], T_Result],
        new_shares: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.TRENDING_IN_COLLABORATORS:
            return trending_in_collaborators()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.TRENDING_IN_DOMAIN:
            return trending_in_domain()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.FREQUENTLY_VIEWED:
            return frequently_viewed()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.FREQUENTLY_EDITED:
            return frequently_edited()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.NEW_UPDATES:
            return new_updates()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.NEW_COMMENTS:
            return new_comments()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.EVENT_DESCRIPTION:
            return event_description()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.EVENT_ATTACHMENT:
            return event_attachment()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.EVENT_METADATA_ATTACHMENT:
            return event_metadata_attachment()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.MINED_DOCUMENT:
            return mined_document()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.NEW_MENTIONS:
            return new_mentions()
        if self is EnterpriseTopazSidekickCommonDocumentJustificationReason.NEW_SHARES:
            return new_shares()
