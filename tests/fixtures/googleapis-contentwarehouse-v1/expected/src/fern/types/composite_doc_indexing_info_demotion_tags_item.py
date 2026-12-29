

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeDocIndexingInfoDemotionTagsItem(enum.StrEnum):
    DEMOTION_TYPE_NONE = "DEMOTION_TYPE_NONE"
    DEMOTION_TYPE_BADURLS_DEMOTE = "DEMOTION_TYPE_BADURLS_DEMOTE"

    def visit(
        self,
        demotion_type_none: typing.Callable[[], T_Result],
        demotion_type_badurls_demote: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompositeDocIndexingInfoDemotionTagsItem.DEMOTION_TYPE_NONE:
            return demotion_type_none()
        if self is CompositeDocIndexingInfoDemotionTagsItem.DEMOTION_TYPE_BADURLS_DEMOTE:
            return demotion_type_badurls_demote()
