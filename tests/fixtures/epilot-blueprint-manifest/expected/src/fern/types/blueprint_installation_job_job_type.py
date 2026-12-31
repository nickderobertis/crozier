

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintInstallationJobJobType(enum.StrEnum):
    INSTALL = "install"

    def visit(self, install: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintInstallationJobJobType.INSTALL:
            return install()
