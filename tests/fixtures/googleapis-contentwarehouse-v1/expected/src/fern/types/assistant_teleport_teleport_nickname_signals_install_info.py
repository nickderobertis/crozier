

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantTeleportTeleportNicknameSignalsInstallInfo(enum.StrEnum):
    """
    Indicates whether the user has the app installed.
    """

    INSTALLATION_INFORMATION_UNAVAILABLE = "INSTALLATION_INFORMATION_UNAVAILABLE"
    IS_INSTALLED_APP = "IS_INSTALLED_APP"
    IS_NOT_INSTALLED_APP = "IS_NOT_INSTALLED_APP"

    def visit(
        self,
        installation_information_unavailable: typing.Callable[[], T_Result],
        is_installed_app: typing.Callable[[], T_Result],
        is_not_installed_app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantTeleportTeleportNicknameSignalsInstallInfo.INSTALLATION_INFORMATION_UNAVAILABLE:
            return installation_information_unavailable()
        if self is AssistantTeleportTeleportNicknameSignalsInstallInfo.IS_INSTALLED_APP:
            return is_installed_app()
        if self is AssistantTeleportTeleportNicknameSignalsInstallInfo.IS_NOT_INSTALLED_APP:
            return is_not_installed_app()
