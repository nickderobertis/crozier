

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePlanRequestManifestFilePathSource(enum.StrEnum):
    """
    Source of the manifest
    """

    FILE = "file"
    MARKETPLACE = "marketplace"
    SANDBOX = "sandbox"

    def visit(
        self,
        file: typing.Callable[[], T_Result],
        marketplace: typing.Callable[[], T_Result],
        sandbox: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreatePlanRequestManifestFilePathSource.FILE:
            return file()
        if self is CreatePlanRequestManifestFilePathSource.MARKETPLACE:
            return marketplace()
        if self is CreatePlanRequestManifestFilePathSource.SANDBOX:
            return sandbox()
