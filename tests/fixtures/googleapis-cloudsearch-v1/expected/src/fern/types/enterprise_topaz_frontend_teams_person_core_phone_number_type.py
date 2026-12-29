

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    MOBILE = "MOBILE"
    OFFICE = "OFFICE"
    OTHER = "OTHER"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        office: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType.MOBILE:
            return mobile()
        if self is EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType.OFFICE:
            return office()
        if self is EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType.OTHER:
            return other()
