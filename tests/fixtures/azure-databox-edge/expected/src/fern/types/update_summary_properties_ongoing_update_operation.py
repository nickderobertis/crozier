

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateSummaryPropertiesOngoingUpdateOperation(enum.StrEnum):
    """
    The current update operation.
    """

    NONE = "None"
    SCAN = "Scan"
    DOWNLOAD = "Download"
    INSTALL = "Install"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        scan: typing.Callable[[], T_Result],
        download: typing.Callable[[], T_Result],
        install: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateSummaryPropertiesOngoingUpdateOperation.NONE:
            return none()
        if self is UpdateSummaryPropertiesOngoingUpdateOperation.SCAN:
            return scan()
        if self is UpdateSummaryPropertiesOngoingUpdateOperation.DOWNLOAD:
            return download()
        if self is UpdateSummaryPropertiesOngoingUpdateOperation.INSTALL:
            return install()
