

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobPropertiesCurrentStage(enum.StrEnum):
    """
    Current stage of the update operation.
    """

    UNKNOWN = "Unknown"
    INITIAL = "Initial"
    SCAN_STARTED = "ScanStarted"
    SCAN_COMPLETE = "ScanComplete"
    SCAN_FAILED = "ScanFailed"
    DOWNLOAD_STARTED = "DownloadStarted"
    DOWNLOAD_COMPLETE = "DownloadComplete"
    DOWNLOAD_FAILED = "DownloadFailed"
    INSTALL_STARTED = "InstallStarted"
    INSTALL_COMPLETE = "InstallComplete"
    INSTALL_FAILED = "InstallFailed"
    REBOOT_INITIATED = "RebootInitiated"
    SUCCESS = "Success"
    FAILURE = "Failure"
    RESCAN_STARTED = "RescanStarted"
    RESCAN_COMPLETE = "RescanComplete"
    RESCAN_FAILED = "RescanFailed"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        initial: typing.Callable[[], T_Result],
        scan_started: typing.Callable[[], T_Result],
        scan_complete: typing.Callable[[], T_Result],
        scan_failed: typing.Callable[[], T_Result],
        download_started: typing.Callable[[], T_Result],
        download_complete: typing.Callable[[], T_Result],
        download_failed: typing.Callable[[], T_Result],
        install_started: typing.Callable[[], T_Result],
        install_complete: typing.Callable[[], T_Result],
        install_failed: typing.Callable[[], T_Result],
        reboot_initiated: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        rescan_started: typing.Callable[[], T_Result],
        rescan_complete: typing.Callable[[], T_Result],
        rescan_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobPropertiesCurrentStage.UNKNOWN:
            return unknown()
        if self is JobPropertiesCurrentStage.INITIAL:
            return initial()
        if self is JobPropertiesCurrentStage.SCAN_STARTED:
            return scan_started()
        if self is JobPropertiesCurrentStage.SCAN_COMPLETE:
            return scan_complete()
        if self is JobPropertiesCurrentStage.SCAN_FAILED:
            return scan_failed()
        if self is JobPropertiesCurrentStage.DOWNLOAD_STARTED:
            return download_started()
        if self is JobPropertiesCurrentStage.DOWNLOAD_COMPLETE:
            return download_complete()
        if self is JobPropertiesCurrentStage.DOWNLOAD_FAILED:
            return download_failed()
        if self is JobPropertiesCurrentStage.INSTALL_STARTED:
            return install_started()
        if self is JobPropertiesCurrentStage.INSTALL_COMPLETE:
            return install_complete()
        if self is JobPropertiesCurrentStage.INSTALL_FAILED:
            return install_failed()
        if self is JobPropertiesCurrentStage.REBOOT_INITIATED:
            return reboot_initiated()
        if self is JobPropertiesCurrentStage.SUCCESS:
            return success()
        if self is JobPropertiesCurrentStage.FAILURE:
            return failure()
        if self is JobPropertiesCurrentStage.RESCAN_STARTED:
            return rescan_started()
        if self is JobPropertiesCurrentStage.RESCAN_COMPLETE:
            return rescan_complete()
        if self is JobPropertiesCurrentStage.RESCAN_FAILED:
            return rescan_failed()
