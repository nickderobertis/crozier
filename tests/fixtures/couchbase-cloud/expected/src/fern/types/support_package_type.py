

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SupportPackageType(enum.StrEnum):
    ENTERPRISE = "enterprise"
    DEVELOPER_PRO = "developerPro"
    FORUM_SUPPORT = "forumSupport"

    def visit(
        self,
        enterprise: typing.Callable[[], T_Result],
        developer_pro: typing.Callable[[], T_Result],
        forum_support: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SupportPackageType.ENTERPRISE:
            return enterprise()
        if self is SupportPackageType.DEVELOPER_PRO:
            return developer_pro()
        if self is SupportPackageType.FORUM_SUPPORT:
            return forum_support()
