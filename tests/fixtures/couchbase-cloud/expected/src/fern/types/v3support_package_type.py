

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3SupportPackageType(enum.StrEnum):
    BASIC = "Basic"
    DEVELOPER_PRO = "DeveloperPro"
    ENTERPRISE = "Enterprise"

    def visit(
        self,
        basic: typing.Callable[[], T_Result],
        developer_pro: typing.Callable[[], T_Result],
        enterprise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V3SupportPackageType.BASIC:
            return basic()
        if self is V3SupportPackageType.DEVELOPER_PRO:
            return developer_pro()
        if self is V3SupportPackageType.ENTERPRISE:
            return enterprise()
