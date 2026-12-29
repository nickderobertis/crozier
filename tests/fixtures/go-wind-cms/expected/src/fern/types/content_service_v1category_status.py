

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1CategoryStatus(enum.StrEnum):
    """
    分类状态
    """

    CATEGORY_STATUS_UNSPECIFIED = "CATEGORY_STATUS_UNSPECIFIED"
    CATEGORY_STATUS_ACTIVE = "CATEGORY_STATUS_ACTIVE"
    CATEGORY_STATUS_HIDDEN = "CATEGORY_STATUS_HIDDEN"
    CATEGORY_STATUS_ARCHIVED = "CATEGORY_STATUS_ARCHIVED"

    def visit(
        self,
        category_status_unspecified: typing.Callable[[], T_Result],
        category_status_active: typing.Callable[[], T_Result],
        category_status_hidden: typing.Callable[[], T_Result],
        category_status_archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1CategoryStatus.CATEGORY_STATUS_UNSPECIFIED:
            return category_status_unspecified()
        if self is ContentServiceV1CategoryStatus.CATEGORY_STATUS_ACTIVE:
            return category_status_active()
        if self is ContentServiceV1CategoryStatus.CATEGORY_STATUS_HIDDEN:
            return category_status_hidden()
        if self is ContentServiceV1CategoryStatus.CATEGORY_STATUS_ARCHIVED:
            return category_status_archived()
