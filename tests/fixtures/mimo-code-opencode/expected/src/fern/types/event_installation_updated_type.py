

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventInstallationUpdatedType(enum.StrEnum):
    INSTALLATION_UPDATED = "installation.updated"

    def visit(self, installation_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventInstallationUpdatedType.INSTALLATION_UPDATED:
            return installation_updated()
