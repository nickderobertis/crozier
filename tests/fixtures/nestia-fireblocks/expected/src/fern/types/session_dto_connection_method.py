

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionDtoConnectionMethod(enum.StrEnum):
    """
    The method through which the connection was established
    """

    DESKTOP = "DESKTOP"
    MOBILE = "MOBILE"
    API = "API"

    def visit(
        self,
        desktop: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        api: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionDtoConnectionMethod.DESKTOP:
            return desktop()
        if self is SessionDtoConnectionMethod.MOBILE:
            return mobile()
        if self is SessionDtoConnectionMethod.API:
            return api()
