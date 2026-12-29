

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppMobilityServiceLevel(enum.StrEnum):
    """
    This attribute provides an option for the application instance (server) to communicate with the application client before relocating this application instance to another MEC host.
    """

    APP_MOBILITY_NOT_ALLOWED = "APP_MOBILITY_NOT_ALLOWED"
    APP_MOBILITY_WITH_CONFIRMATION = "APP_MOBILITY_WITH_CONFIRMATION"
    APP_MOBILITY_WITHOUT_CONFIRMATION = "APP_MOBILITY_WITHOUT_CONFIRMATION"

    def visit(
        self,
        app_mobility_not_allowed: typing.Callable[[], T_Result],
        app_mobility_with_confirmation: typing.Callable[[], T_Result],
        app_mobility_without_confirmation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppMobilityServiceLevel.APP_MOBILITY_NOT_ALLOWED:
            return app_mobility_not_allowed()
        if self is AppMobilityServiceLevel.APP_MOBILITY_WITH_CONFIRMATION:
            return app_mobility_with_confirmation()
        if self is AppMobilityServiceLevel.APP_MOBILITY_WITHOUT_CONFIRMATION:
            return app_mobility_without_confirmation()
