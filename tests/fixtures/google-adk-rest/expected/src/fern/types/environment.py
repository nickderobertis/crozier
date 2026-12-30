

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Environment(enum.StrEnum):
    """
    The environment being operated.
    """

    ENVIRONMENT_UNSPECIFIED = "ENVIRONMENT_UNSPECIFIED"
    ENVIRONMENT_BROWSER = "ENVIRONMENT_BROWSER"
    ENVIRONMENT_MOBILE = "ENVIRONMENT_MOBILE"
    ENVIRONMENT_DESKTOP = "ENVIRONMENT_DESKTOP"

    def visit(
        self,
        environment_unspecified: typing.Callable[[], T_Result],
        environment_browser: typing.Callable[[], T_Result],
        environment_mobile: typing.Callable[[], T_Result],
        environment_desktop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Environment.ENVIRONMENT_UNSPECIFIED:
            return environment_unspecified()
        if self is Environment.ENVIRONMENT_BROWSER:
            return environment_browser()
        if self is Environment.ENVIRONMENT_MOBILE:
            return environment_mobile()
        if self is Environment.ENVIRONMENT_DESKTOP:
            return environment_desktop()
