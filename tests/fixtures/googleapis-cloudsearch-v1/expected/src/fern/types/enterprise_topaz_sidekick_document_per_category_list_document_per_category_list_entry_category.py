

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory(enum.StrEnum):
    UNKNOWN_DOCUMENT = "UNKNOWN_DOCUMENT"
    ACTIONABLE = "ACTIONABLE"
    VIEWED = "VIEWED"
    REPLIED = "REPLIED"
    MENTION_VIEWED = "MENTION_VIEWED"
    MENTION_REPLIED = "MENTION_REPLIED"
    MENTION_NOT_VIEWED = "MENTION_NOT_VIEWED"
    SHARED_AND_VIEWED = "SHARED_AND_VIEWED"
    SHARED_NOT_VIEWED = "SHARED_NOT_VIEWED"
    EDITED = "EDITED"

    def visit(
        self,
        unknown_document: typing.Callable[[], T_Result],
        actionable: typing.Callable[[], T_Result],
        viewed: typing.Callable[[], T_Result],
        replied: typing.Callable[[], T_Result],
        mention_viewed: typing.Callable[[], T_Result],
        mention_replied: typing.Callable[[], T_Result],
        mention_not_viewed: typing.Callable[[], T_Result],
        shared_and_viewed: typing.Callable[[], T_Result],
        shared_not_viewed: typing.Callable[[], T_Result],
        edited: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.UNKNOWN_DOCUMENT:
            return unknown_document()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.ACTIONABLE:
            return actionable()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.VIEWED:
            return viewed()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.REPLIED:
            return replied()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.MENTION_VIEWED:
            return mention_viewed()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.MENTION_REPLIED:
            return mention_replied()
        if (
            self
            is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.MENTION_NOT_VIEWED
        ):
            return mention_not_viewed()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.SHARED_AND_VIEWED:
            return shared_and_viewed()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.SHARED_NOT_VIEWED:
            return shared_not_viewed()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory.EDITED:
            return edited()
