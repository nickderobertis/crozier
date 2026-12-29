

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobPropertiesJobType(enum.StrEnum):
    """
    The type of the job.
    """

    INVALID = "Invalid"
    SCAN_FOR_UPDATES = "ScanForUpdates"
    DOWNLOAD_UPDATES = "DownloadUpdates"
    INSTALL_UPDATES = "InstallUpdates"
    REFRESH_SHARE = "RefreshShare"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        scan_for_updates: typing.Callable[[], T_Result],
        download_updates: typing.Callable[[], T_Result],
        install_updates: typing.Callable[[], T_Result],
        refresh_share: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobPropertiesJobType.INVALID:
            return invalid()
        if self is JobPropertiesJobType.SCAN_FOR_UPDATES:
            return scan_for_updates()
        if self is JobPropertiesJobType.DOWNLOAD_UPDATES:
            return download_updates()
        if self is JobPropertiesJobType.INSTALL_UPDATES:
            return install_updates()
        if self is JobPropertiesJobType.REFRESH_SHARE:
            return refresh_share()
