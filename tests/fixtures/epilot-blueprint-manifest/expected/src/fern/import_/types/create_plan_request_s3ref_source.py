

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePlanRequestS3RefSource(enum.StrEnum):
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
        if self is CreatePlanRequestS3RefSource.FILE:
            return file()
        if self is CreatePlanRequestS3RefSource.MARKETPLACE:
            return marketplace()
        if self is CreatePlanRequestS3RefSource.SANDBOX:
            return sandbox()
