

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1TagStatus(enum.StrEnum):
    """
    标签状态
    """

    TAG_STATUS_UNSPECIFIED = "TAG_STATUS_UNSPECIFIED"
    TAG_STATUS_ACTIVE = "TAG_STATUS_ACTIVE"
    TAG_STATUS_HIDDEN = "TAG_STATUS_HIDDEN"
    TAG_STATUS_ARCHIVED = "TAG_STATUS_ARCHIVED"

    def visit(
        self,
        tag_status_unspecified: typing.Callable[[], T_Result],
        tag_status_active: typing.Callable[[], T_Result],
        tag_status_hidden: typing.Callable[[], T_Result],
        tag_status_archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1TagStatus.TAG_STATUS_UNSPECIFIED:
            return tag_status_unspecified()
        if self is ContentServiceV1TagStatus.TAG_STATUS_ACTIVE:
            return tag_status_active()
        if self is ContentServiceV1TagStatus.TAG_STATUS_HIDDEN:
            return tag_status_hidden()
        if self is ContentServiceV1TagStatus.TAG_STATUS_ARCHIVED:
            return tag_status_archived()
