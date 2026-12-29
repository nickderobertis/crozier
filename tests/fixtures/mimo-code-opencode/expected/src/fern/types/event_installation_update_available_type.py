

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventInstallationUpdateAvailableType(enum.StrEnum):
    INSTALLATION_UPDATE_AVAILABLE = "installation.update-available"

    def visit(self, installation_update_available: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventInstallationUpdateAvailableType.INSTALLATION_UPDATE_AVAILABLE:
            return installation_update_available()
