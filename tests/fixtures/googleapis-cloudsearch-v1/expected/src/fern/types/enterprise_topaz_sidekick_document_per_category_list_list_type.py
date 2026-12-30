

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickDocumentPerCategoryListListType(enum.StrEnum):
    UNKNOWN_LIST_TYPE = "UNKNOWN_LIST_TYPE"
    MENTIONS = "MENTIONS"
    SHARES = "SHARES"
    NEEDS_ATTENTION = "NEEDS_ATTENTION"
    VIEWS = "VIEWS"
    EDITS = "EDITS"

    def visit(
        self,
        unknown_list_type: typing.Callable[[], T_Result],
        mentions: typing.Callable[[], T_Result],
        shares: typing.Callable[[], T_Result],
        needs_attention: typing.Callable[[], T_Result],
        views: typing.Callable[[], T_Result],
        edits: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.UNKNOWN_LIST_TYPE:
            return unknown_list_type()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.MENTIONS:
            return mentions()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.SHARES:
            return shares()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.NEEDS_ATTENTION:
            return needs_attention()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.VIEWS:
            return views()
        if self is EnterpriseTopazSidekickDocumentPerCategoryListListType.EDITS:
            return edits()
