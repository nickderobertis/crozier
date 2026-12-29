

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SiteServiceV1SiteStatus(enum.StrEnum):
    """
    站点状态
    """

    SITE_STATUS_UNSPECIFIED = "SITE_STATUS_UNSPECIFIED"
    SITE_STATUS_ACTIVE = "SITE_STATUS_ACTIVE"
    SITE_STATUS_INACTIVE = "SITE_STATUS_INACTIVE"
    SITE_STATUS_MAINTENANCE = "SITE_STATUS_MAINTENANCE"

    def visit(
        self,
        site_status_unspecified: typing.Callable[[], T_Result],
        site_status_active: typing.Callable[[], T_Result],
        site_status_inactive: typing.Callable[[], T_Result],
        site_status_maintenance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SiteServiceV1SiteStatus.SITE_STATUS_UNSPECIFIED:
            return site_status_unspecified()
        if self is SiteServiceV1SiteStatus.SITE_STATUS_ACTIVE:
            return site_status_active()
        if self is SiteServiceV1SiteStatus.SITE_STATUS_INACTIVE:
            return site_status_inactive()
        if self is SiteServiceV1SiteStatus.SITE_STATUS_MAINTENANCE:
            return site_status_maintenance()
