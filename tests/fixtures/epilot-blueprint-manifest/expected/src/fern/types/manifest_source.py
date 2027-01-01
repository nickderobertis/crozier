

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ManifestSource(enum.StrEnum):
    FILE = "file"
    MARKETPLACE = "marketplace"
    SANDBOX = "sandbox"

    def visit(
        self,
        file: typing.Callable[[], T_Result],
        marketplace: typing.Callable[[], T_Result],
        sandbox: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ManifestSource.FILE:
            return file()
        if self is ManifestSource.MARKETPLACE:
            return marketplace()
        if self is ManifestSource.SANDBOX:
            return sandbox()
