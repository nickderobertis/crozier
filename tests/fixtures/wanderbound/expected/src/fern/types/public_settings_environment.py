

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicSettingsEnvironment(enum.StrEnum):
    LOCAL = "local"
    PRODUCTION = "production"

    def visit(self, local: typing.Callable[[], T_Result], production: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicSettingsEnvironment.LOCAL:
            return local()
        if self is PublicSettingsEnvironment.PRODUCTION:
            return production()
